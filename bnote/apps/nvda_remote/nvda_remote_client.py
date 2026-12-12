"""
bnote project
Date : 2026-12-12
Licence : Ce fichier est libre de droit. Vous pouvez le modifier et le redistribuer à votre guise.

NVDA Remote client (leader / "master" side).

This module speaks the NVDA Remote relay protocol (version 2, see NVDA source/_remoteClient):
 - TLS socket to a relay server (default port 6837),
 - one JSON object per line, UTF-8,
 - the leader joins a channel (the "key") with connection_type "master".

This module has no dependency on the other bnote modules, so that it can be tested alone.
The events are given to the owner through a callback, called from the network thread:
   on_event(event_name: str, **data)
Events:
   "state"           state=<ConnectionState value>
   "joined"          followers=<int>             (channel joined, number of controlled computers)
   "followers"       followers=<int>             (a controlled computer came or left)
   "speak"           text=<str>
   "cancel"
   "pause"           switch=<bool>
   "tone"            hz=<float> length=<int> left=<int> right=<int>
   "wave"            file_name=<str>
   "display"         cells=<list[int]>
   "motd"            text=<str>
   "error"           reason=<str>                (see ERROR_* constants)
   "certificate"     fingerprint=<str>           (server certificate cannot be verified)
"""

import hashlib
import json
import logging
import queue
import socket
import ssl
import threading
from enum import Enum

log = logging.getLogger(__name__)

PROTOCOL_VERSION = 2
DEFAULT_PORT = 6837
CONNECTION_TYPE_LEADER = "master"
CONNECTION_TYPE_FOLLOWER = "slave"

ERROR_CONNECTION = "connection"
ERROR_CERTIFICATE = "certificate"
ERROR_VERSION_MISMATCH = "version_mismatch"
ERROR_NVDA_NOT_CONNECTED = "nvda_not_connected"
ERROR_SERVER = "server"


class ConnectionState(Enum):
    DISCONNECTED = "disconnected"
    CONNECTING = "connecting"
    CONNECTED = "connected"


def parse_address(address, default_port=DEFAULT_PORT):
    """
    Split "host", "host:port" or "[ipv6]:port" in (host, port).
    A bad or missing port gives default_port. Returns (None, port) if no host.
    """
    address = (address or "").strip()
    if address.lower().startswith("nvdaremote://"):
        address = address[len("nvdaremote://") :]
    # Remove the query string of nvdaremote:// urls.
    address = address.split("?", 1)[0].strip("/")
    host, port = address, default_port
    if address.startswith("["):
        end = address.find("]")
        if end > 0:
            host = address[1:end]
            rest = address[end + 1 :]
            if rest.startswith(":") and rest[1:].isdigit():
                port = int(rest[1:])
    elif address.count(":") == 1:
        host, _, port_text = address.partition(":")
        if port_text.isdigit() and 0 < int(port_text) < 65536:
            port = int(port_text)
    return (host or None), port


def speech_sequence_to_text(sequence):
    """
    Convert the sequence of a "speak" message in a text.
    NVDA gives a list of strings and of speech commands. A command is a list [class_name, attributes]
    and is ignored: only the strings are spoken.
    """
    parts = []
    for item in sequence or []:
        if isinstance(item, str):
            item = item.strip()
            if item:
                parts.append(item)
    return " ".join(parts)


def certificate_fingerprint(der_certificate: bytes) -> str:
    """Same fingerprint as NVDA: sha256 of the DER certificate, hexadecimal, lower case."""
    return hashlib.sha256(der_certificate).hexdigest().lower()


class NvdaRemoteClient:
    """
    Client of an NVDA Remote relay server, in leader mode.
    """

    # Seconds between two connection tries.
    RECONNECT_DELAY = 5
    # Timeout of the TCP connection and of the TLS handshake.
    CONNECT_TIMEOUT = 15

    def __init__(self, on_event):
        self._on_event = on_event
        self._host = None
        self._port = DEFAULT_PORT
        self._key = ""
        self._trusted_fingerprint = ""
        self._ssl_context_factory = None
        self._state = ConnectionState.DISCONNECTED
        self._state_lock = threading.Lock()
        self._thread = None
        self._stop_event = threading.Event()
        self._socket = None
        self._send_queue = queue.Queue()
        self._followers = set()
        # Braille display info sent to the controlled computer.
        self._braille_name = "bnote"
        self._braille_cells = 0

    # ------------------------------------------------------------------
    # Public API
    @property
    def state(self):
        return self._state

    @property
    def followers_count(self):
        return len(self._followers)

    def connect(self, host, port, key, trusted_fingerprint=""):
        """
        Start the connection, and keep it alive (reconnection each RECONNECT_DELAY seconds) until disconnect().
        """
        self.disconnect()
        self._host = host
        self._port = port or DEFAULT_PORT
        self._key = key
        self._trusted_fingerprint = (trusted_fingerprint or "").strip().lower()
        self._stop_event = threading.Event()
        self._send_queue = queue.Queue()
        self._followers = set()
        self._set_state(ConnectionState.CONNECTING)
        self._thread = threading.Thread(
            target=self._run, args=(self._stop_event,), name="nvda_remote", daemon=True
        )
        self._thread.start()

    def disconnect(self):
        self._stop_event.set()
        self._send_queue.put(None)
        sock = self._socket
        if sock is not None:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            try:
                sock.close()
            except OSError:
                pass
        thread = self._thread
        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout=3)
        self._thread = None
        self._set_state(ConnectionState.DISCONNECTED)

    def send_key(self, vk_code, extended=False, pressed=True, scan_code=None):
        self.send(
            "key",
            vk_code=vk_code,
            extended=extended,
            pressed=pressed,
            scan_code=scan_code,
        )

    def send_braille_info(self, name=None, num_cells=None):
        """Tell the controlled computer the size of the braille display."""
        if name is not None:
            self._braille_name = name
        if num_cells is not None:
            self._braille_cells = num_cells
        self.send(
            "set_braille_info", name=self._braille_name, numCells=self._braille_cells
        )

    def send_braille_script(self, script_name, **kwargs):
        """
        Ask the controlled NVDA to run a global command of braille display (scroll, route...).
        The command is a NVDA global script, for example "braille_scrollForward" or "braille_routeTo".
        """
        self.send(
            "braille_input",
            source="bnote",
            model="bnote",
            id=script_name,
            scriptPath=["globalCommands", "GlobalCommands", script_name],
            **kwargs,
        )

    def send(self, message_type, **payload):
        """Queue a message. Dropped if not connected."""
        if self._state != ConnectionState.CONNECTED:
            return False
        payload["type"] = message_type
        self._send_queue.put(
            json.dumps(payload, ensure_ascii=False).encode("utf-8") + b"\n"
        )
        return True

    # ------------------------------------------------------------------
    # Internals
    def _set_state(self, state):
        with self._state_lock:
            if state == self._state:
                return
            self._state = state
        self._emit("state", state=state.value)

    def _emit(self, event, **data):
        try:
            self._on_event(event, **data)
        except Exception:
            log.exception("nvda remote event callback failed")

    def _run(self, stop_event):
        """Connection thread: connect, read, reconnect."""
        while not stop_event.is_set():
            try:
                self._session(stop_event)
            except _FatalError as error:
                self._emit("error", reason=error.reason)
                if error.certificate_fingerprint:
                    self._emit("certificate", fingerprint=error.certificate_fingerprint)
                break
            except (OSError, ssl.SSLError, ValueError) as error:
                log.warning("nvda remote connection lost: %r", error)
            self._socket = None
            if stop_event.is_set():
                break
            if self._state == ConnectionState.CONNECTED:
                self._followers = set()
            self._set_state(ConnectionState.CONNECTING)
            self._emit("error", reason=ERROR_CONNECTION)
            stop_event.wait(self.RECONNECT_DELAY)
        if not stop_event.is_set():
            self._set_state(ConnectionState.DISCONNECTED)

    def _create_context(self, verify):
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        if verify:
            context.load_default_certs()
            context.check_hostname = True
            context.verify_mode = ssl.CERT_REQUIRED
        else:
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
        return context

    def _open_socket(self, verify):
        raw = socket.create_connection(
            (self._host, self._port), timeout=self.CONNECT_TIMEOUT
        )
        raw.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        raw.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
        try:
            return self._create_context(verify).wrap_socket(
                raw, server_hostname=self._host
            )
        except Exception:
            raw.close()
            raise

    def _connect_socket(self):
        """
        Open the TLS socket. If the certificate cannot be verified, it is accepted only if its fingerprint is
        the trusted one, else a "certificate" event gives the fingerprint to let the user trust it.
        """
        try:
            return self._open_socket(verify=True)
        except ssl.SSLCertVerificationError:
            pass
        sock = self._open_socket(verify=False)
        fingerprint = certificate_fingerprint(sock.getpeercert(True))
        if self._trusted_fingerprint and fingerprint == self._trusted_fingerprint:
            return sock
        sock.close()
        raise _FatalError(ERROR_CERTIFICATE, fingerprint)

    def _session(self, stop_event):
        sock = self._connect_socket()
        self._socket = sock
        sock.settimeout(1)
        writer = threading.Thread(
            target=self._write_loop,
            args=(sock, stop_event),
            name="nvda_remote_tx",
            daemon=True,
        )
        # Messages queued before this connection must not be replayed.
        self._send_queue = queue.Queue()
        self._write_raw(sock, "protocol_version", version=PROTOCOL_VERSION)
        self._write_raw(
            sock, "join", channel=self._key, connection_type=CONNECTION_TYPE_LEADER
        )
        self._set_state(ConnectionState.CONNECTED)
        writer.start()
        try:
            self._read_loop(sock, stop_event)
        finally:
            self._send_queue.put(None)
            try:
                sock.close()
            except OSError:
                pass
            writer.join(timeout=2)

    @staticmethod
    def _write_raw(sock, message_type, **payload):
        payload["type"] = message_type
        sock.sendall(json.dumps(payload).encode("utf-8") + b"\n")

    def _write_loop(self, sock, stop_event):
        send_queue = self._send_queue
        while not stop_event.is_set():
            item = send_queue.get()
            if item is None:
                return
            try:
                sock.sendall(item)
            except OSError:
                return

    def _read_loop(self, sock, stop_event):
        buffer = b""
        while not stop_event.is_set():
            try:
                data = sock.recv(16384)
            except (socket.timeout, ssl.SSLWantReadError):
                continue
            if not data:
                return
            buffer += data
            while b"\n" in buffer:
                line, _, buffer = buffer.partition(b"\n")
                if line.strip():
                    self._handle_line(line)

    def _handle_line(self, line):
        try:
            message = json.loads(line)
        except ValueError:
            log.warning("nvda remote: invalid message %r", line[:80])
            return
        if not isinstance(message, dict):
            return
        self.handle_message(message)

    def handle_message(self, message):
        """Dispatch a received message (public to be testable without network)."""
        message_type = message.get("type")
        if message_type == "channel_joined":
            self._followers = {
                client.get("id")
                for client in message.get("clients") or []
                if client.get("connection_type") == CONNECTION_TYPE_FOLLOWER
            }
            self._emit("joined", followers=len(self._followers))
        elif message_type == "client_joined":
            client = message.get("client") or {}
            if client.get("connection_type") == CONNECTION_TYPE_FOLLOWER:
                self._followers.add(client.get("id"))
                self._emit("followers", followers=len(self._followers))
        elif message_type == "client_left":
            client = message.get("client") or {}
            if client.get("connection_type") == CONNECTION_TYPE_FOLLOWER:
                self._followers.discard(client.get("id"))
                self._emit("followers", followers=len(self._followers))
        elif message_type == "speak":
            text = speech_sequence_to_text(message.get("sequence"))
            if text:
                self._emit("speak", text=text)
        elif message_type == "cancel":
            self._emit("cancel")
        elif message_type == "pause_speech":
            self._emit("pause", switch=bool(message.get("switch")))
        elif message_type == "tone":
            self._emit(
                "tone",
                hz=float(message.get("hz", 0)),
                length=int(message.get("length", 0)),
                left=int(message.get("left", 50)),
                right=int(message.get("right", 50)),
            )
        elif message_type == "wave":
            self._emit("wave", file_name=str(message.get("fileName", "")))
        elif message_type == "display":
            cells = message.get("cells")
            if isinstance(cells, list):
                self._emit("display", cells=[int(cell) & 0xFF for cell in cells])
        elif message_type == "motd":
            self._emit("motd", text=str(message.get("motd", "")))
        elif message_type == "version_mismatch":
            self._emit("error", reason=ERROR_VERSION_MISMATCH)
        elif message_type == "nvda_not_connected":
            self._emit("error", reason=ERROR_NVDA_NOT_CONNECTED)
        elif message_type == "error":
            self._emit("error", reason=ERROR_SERVER)
        # ping, set_braille_info, set_clipboard_text... : nothing to do.


class _FatalError(Exception):
    """Error that stops the reconnection."""

    def __init__(self, reason, certificate_fingerprint=None):
        super().__init__(reason)
        self.reason = reason
        self.certificate_fingerprint = certificate_fingerprint
