"""
bnote project
Date : 2026-12-12
Licence : This file is free of rights. You can modify and redistribute it as you wish.

Tests of the pure modules of the NVDA Remote application (no bnote device, no vlc needed).
Run directly (do not import the bnote package, it needs the device):  python3 bnote/apps/nvda_remote/test_nvda_remote.py
"""

import importlib.util
import json
import queue
import shutil
import socket
import ssl
import subprocess
import tempfile
import threading
import unittest
import wave
from pathlib import Path

HERE = Path(__file__).parent


def _load(name):
    """Load a module of this folder without importing the bnote package (it needs the device libraries)."""
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


client_module = _load("nvda_remote_client")
keys = _load("nvda_remote_keys")
sounds = _load("nvda_remote_sounds")


class ParseAddressTest(unittest.TestCase):
    def test_parse_address(self):
        parse = client_module.parse_address
        self.assertEqual(parse("example.org"), ("example.org", 6837))
        self.assertEqual(parse("example.org:1234"), ("example.org", 1234))
        self.assertEqual(parse(" example.org:bad "), ("example.org", 6837))
        self.assertEqual(parse("[::1]:99"), ("::1", 99))
        self.assertEqual(parse("[::1]"), ("::1", 6837))
        self.assertEqual(parse("nvdaremote://h.org:7?key=a&mode=master"), ("h.org", 7))
        self.assertEqual(parse(""), (None, 6837))

    def test_speech_sequence(self):
        sequence = ["Hello", ["IndexCommand", {"index": 1}], " world ", "", ["X", {}]]
        self.assertEqual(client_module.speech_sequence_to_text(sequence), "Hello world")
        self.assertEqual(client_module.speech_sequence_to_text(None), "")


class MessageDispatchTest(unittest.TestCase):
    def setUp(self):
        self.events = []
        self.client = client_module.NvdaRemoteClient(
            lambda name, **data: self.events.append((name, data))
        )

    def test_messages(self):
        handle = self.client.handle_message
        handle(
            {
                "type": "channel_joined",
                "clients": [
                    {"id": 1, "connection_type": "slave"},
                    {"id": 2, "connection_type": "master"},
                ],
            }
        )
        handle(
            {"type": "client_joined", "client": {"id": 3, "connection_type": "slave"}}
        )
        handle({"type": "client_left", "client": {"id": 1, "connection_type": "slave"}})
        handle({"type": "speak", "sequence": ["Hello", ["IndexCommand", {}]]})
        handle({"type": "speak", "sequence": [["IndexCommand", {}]]})
        handle({"type": "cancel"})
        handle({"type": "pause_speech", "switch": True})
        handle({"type": "tone", "hz": 440, "length": 50})
        handle({"type": "wave", "fileName": "C:\\NVDA\\waves\\error.wav"})
        handle({"type": "display", "cells": [1, 255, 256]})
        handle({"type": "nvda_not_connected"})
        handle({"type": "ping"})
        self.assertEqual(
            self.events,
            [
                ("joined", {"followers": 1}),
                ("followers", {"followers": 2}),
                ("followers", {"followers": 1}),
                ("speak", {"text": "Hello"}),
                ("cancel", {}),
                ("pause", {"switch": True}),
                ("tone", {"hz": 440.0, "length": 50, "left": 50, "right": 50}),
                ("wave", {"file_name": "C:\\NVDA\\waves\\error.wav"}),
                ("display", {"cells": [1, 255, 0]}),
                ("error", {"reason": client_module.ERROR_NVDA_NOT_CONNECTED}),
            ],
        )


class KeysTest(unittest.TestCase):
    @staticmethod
    def names(events):
        return [(hex(vk), pressed) for vk, extended, pressed in events]

    def test_arrows_are_extended(self):
        events = keys.command_to_keys("KEY_CARET_RIGHT")
        self.assertEqual(
            events, [(keys.VK_RIGHT, True, True), (keys.VK_RIGHT, True, False)]
        )
        for name, vk in (
            ("KEY_CARET_UP", keys.VK_UP),
            ("KEY_CARET_DOWN", keys.VK_DOWN),
            ("KEY_CARET_LEFT", keys.VK_LEFT),
        ):
            self.assertEqual(keys.command_to_keys(name)[0][0], vk)

    def test_arrow_with_shift(self):
        events = keys.command_to_keys("KEY_CARET_DOWN", keys.FLAG_SHIFT)
        self.assertEqual(
            [(vk, pressed) for vk, _, pressed in events],
            [
                (keys.VK_SHIFT, True),
                (keys.VK_DOWN, True),
                (keys.VK_DOWN, False),
                (keys.VK_SHIFT, False),
            ],
        )

    def test_doc_start_end(self):
        events = keys.command_to_keys("KEY_START_DOC")
        self.assertEqual(
            [(vk, pressed) for vk, _, pressed in events],
            [
                (keys.VK_CONTROL, True),
                (keys.VK_HOME, True),
                (keys.VK_HOME, False),
                (keys.VK_CONTROL, False),
            ],
        )
        self.assertEqual(keys.command_to_keys("KEY_FORWARD"), [])

    def test_letters_and_digits(self):
        self.assertEqual(keys.character_to_keys("a")[0], (ord("A"), False, True))
        upper = keys.character_to_keys("A")
        self.assertEqual(
            [k[0] for k in upper], [keys.VK_SHIFT, ord("A"), ord("A"), keys.VK_SHIFT]
        )
        # French layout: digits need shift, symbols of the digits row do not.
        self.assertEqual(keys.character_to_keys("1", layout="fr")[0][0], keys.VK_SHIFT)
        self.assertEqual(
            keys.character_to_keys("&", layout="fr")[0], (0x31, False, True)
        )
        self.assertEqual(
            keys.character_to_keys("1", layout="us")[0], (0x31, False, True)
        )
        self.assertEqual(
            keys.character_to_keys("é", layout="fr")[0], (0x32, False, True)
        )
        # An accented capital must not become a digit.
        self.assertEqual(keys.character_to_keys("É", layout="fr"), [])

    def test_ctrl_alt_and_altgr(self):
        events = keys.character_to_keys("c", keys.FLAG_CTRL)
        self.assertEqual(
            [(vk, pressed) for vk, _, pressed in events],
            [
                (keys.VK_CONTROL, True),
                (ord("C"), True),
                (ord("C"), False),
                (keys.VK_CONTROL, False),
            ],
        )
        at_sign = keys.character_to_keys("@", layout="fr")
        self.assertEqual(
            [(vk, pressed) for vk, _, pressed in at_sign],
            [
                (keys.VK_CONTROL, True),
                (keys.VK_MENU, True),
                (0x30, True),
                (0x30, False),
                (keys.VK_MENU, False),
                (keys.VK_CONTROL, False),
            ],
        )
        # The same character does not exist on the us layout with AltGr: @ is shift+2.
        us_at = keys.character_to_keys("@", layout="us")
        self.assertEqual(
            [vk for vk, _, _ in us_at], [keys.VK_SHIFT, 0x32, 0x32, keys.VK_SHIFT]
        )

    def test_bramigraphs(self):
        self.assertEqual(
            keys.bramigraph_to_keys("BRAMIGRAPH_SIMPLE_BACKSPACE")[0][0], keys.VK_BACK
        )
        self.assertEqual(keys.bramigraph_to_keys("BRAMIGRAPH_F12")[0][0], 0x7B)
        self.assertEqual(keys.bramigraph_to_keys("BRAMIGRAPH_NUMPAD9")[0][0], 0x69)
        home = keys.bramigraph_to_keys("BRAMIGRAPH_HOME")
        self.assertTrue(home[0][1], "Home is an extended key")
        shift_tab = keys.bramigraph_to_keys("BRAMIGRAPH_SHIFT_TAB")
        self.assertEqual(
            [vk for vk, _, _ in shift_tab],
            [keys.VK_SHIFT, keys.VK_TAB, keys.VK_TAB, keys.VK_SHIFT],
        )
        self.assertEqual(keys.bramigraph_to_keys("BRAMIGRAPH_CAPSLOCKON"), [])
        # Alt alone, and not twice when Alt is already a modifier.
        self.assertEqual(
            len(keys.bramigraph_to_keys("BRAMIGRAPH_MENU", keys.FLAG_ALT)), 2
        )

    def test_windows_key(self):
        events = keys.character_to_keys("d", keys.FLAG_WIN)
        self.assertEqual(
            [(vk, pressed) for vk, _, pressed in events],
            [
                (keys.VK_LWIN, True),
                (ord("D"), True),
                (ord("D"), False),
                (keys.VK_LWIN, False),
            ],
        )
        self.assertTrue(events[0][1], "the Windows key is an extended key")
        # Windows key alone: one tap, not pressed twice.
        alone = keys.bramigraph_to_keys("BRAMIGRAPH_LWIN", keys.FLAG_WIN)
        self.assertEqual(
            [(vk, pressed) for vk, _, pressed in alone],
            [(keys.VK_LWIN, True), (keys.VK_LWIN, False)],
        )

    def test_with_insert(self):
        events = keys.with_insert(keys.character_to_keys("n"))
        self.assertEqual(
            [(vk, pressed) for vk, _, pressed in events],
            [
                (keys.VK_INSERT, True),
                (ord("N"), True),
                (ord("N"), False),
                (keys.VK_INSERT, False),
            ],
        )
        self.assertTrue(events[0][1], "Insert is an extended key")

    def test_all_bramigraphs_exist_in_bnote(self):
        """Every name of the table must be a member of Keyboard.BrailleFunction."""
        source = (HERE.parent.parent / "tools" / "keyboard.py").read_text(
            encoding="utf-8"
        )
        for name in keys.BRAMIGRAPH_TO_VK:
            self.assertIn(f"{name} = object()", source, name)
        for name in list(keys.COMMAND_TO_VK) + list(keys.COMMAND_COMBINATIONS):
            self.assertIn(f"{name} = object()", source, name)


class SoundsTest(unittest.TestCase):
    def test_wave_names(self):
        self.assertEqual(
            sounds.sound_for_wave_file(
                "C:\\Program Files (x86)\\NVDA\\waves\\browseMode.wav"
            ),
            sounds.NVDA_SOUNDS["browsemode"],
        )
        self.assertEqual(
            sounds.sound_for_wave_file("/x/FocusMode.WAV"),
            sounds.NVDA_SOUNDS["focusmode"],
        )
        self.assertEqual(
            sounds.sound_for_wave_file("D:\\addon\\unknown.wav"), sounds.DEFAULT_SOUND
        )
        self.assertEqual(sounds.sound_for_wave_file(""), sounds.DEFAULT_SOUND)

    def test_write_tones(self):
        with tempfile.TemporaryDirectory() as folder:
            path = str(Path(folder) / "t.wav")
            duration = sounds.write_tones(
                path, [(440, 100), (0, 50), (100000, 10)], left=100, right=0
            )
            self.assertEqual(duration, 160)
            with wave.open(path, "rb") as wave_file:
                self.assertEqual(wave_file.getnchannels(), 2)
                frames = wave_file.readframes(wave_file.getnframes())
                expected = sum(sounds.SAMPLE_RATE * ms // 1000 for ms in (100, 50, 10))
                self.assertEqual(wave_file.getnframes(), expected)
            # Right channel is silent (volume 0).
            right = [
                int.from_bytes(frames[i + 2 : i + 4], "little", signed=True)
                for i in range(0, len(frames), 4)
            ]
            self.assertEqual(max(abs(v) for v in right), 0)
            left = [
                int.from_bytes(frames[i : i + 2], "little", signed=True)
                for i in range(0, len(frames), 4)
            ]
            self.assertGreater(max(abs(v) for v in left), 1000)


class FakeRelay:
    """Minimal NVDA Remote relay: one client, TLS with a self-signed certificate."""

    def __init__(self, folder):
        cert, key = str(Path(folder) / "cert.pem"), str(Path(folder) / "key.pem")
        subprocess.run(
            [
                "openssl",
                "req",
                "-x509",
                "-newkey",
                "rsa:2048",
                "-nodes",
                "-keyout",
                key,
                "-out",
                cert,
                "-days",
                "2",
                "-subj",
                "/CN=localhost",
            ],
            check=True,
            capture_output=True,
        )
        self.context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        self.context.load_cert_chain(cert, key)
        with open(cert, "rb") as cert_file:
            der = ssl.PEM_cert_to_DER_cert(cert_file.read().decode())
        self.fingerprint = client_module.certificate_fingerprint(der)
        self.server = socket.socket()
        self.server.bind(("127.0.0.1", 0))
        self.server.listen(5)
        self.port = self.server.getsockname()[1]
        self.received = queue.Queue()
        self.to_send = queue.Queue()
        self.thread = threading.Thread(target=self._serve, daemon=True)
        self.thread.start()

    def _serve(self):
        while True:
            try:
                raw, _ = self.server.accept()
            except OSError:
                return
            try:
                connection = self.context.wrap_socket(raw, server_side=True)
            except (ssl.SSLError, OSError):
                # The client refused the certificate.
                raw.close()
                continue
            connection.settimeout(0.2)
            buffer = b""
            joined = False
            while True:
                try:
                    while not self.to_send.empty() and joined:
                        connection.sendall(self.to_send.get_nowait())
                    data = connection.recv(4096)
                except socket.timeout:
                    continue
                except (OSError, queue.Empty):
                    break
                if not data:
                    break
                buffer += data
                while b"\n" in buffer:
                    line, _, buffer = buffer.partition(b"\n")
                    message = json.loads(line)
                    self.received.put(message)
                    if message["type"] == "join":
                        joined = True
                        reply = {
                            "type": "channel_joined",
                            "channel": message["channel"],
                            "clients": [{"id": 7, "connection_type": "slave"}],
                        }
                        connection.sendall(json.dumps(reply).encode() + b"\n")

    def send(self, **message):
        self.to_send.put(json.dumps(message).encode() + b"\n")

    def close(self):
        self.server.close()


class ClientNetworkTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.folder, True)
        self.relay = FakeRelay(self.folder)
        self.addCleanup(self.relay.close)
        self.events = queue.Queue()
        self.client = client_module.NvdaRemoteClient(
            lambda name, **data: self.events.put((name, data))
        )
        self.addCleanup(self.client.disconnect)

    def wait_event(self, name, timeout=5):
        while True:
            event, data = self.events.get(timeout=timeout)
            if event == name:
                return data

    def test_untrusted_certificate_gives_fingerprint(self):
        self.client.connect("127.0.0.1", self.relay.port, "secret")
        data = self.wait_event("certificate")
        self.assertEqual(data["fingerprint"], self.relay.fingerprint)
        # The connection is not retried after a certificate error.
        self.assertEqual(self.wait_event("state")["state"], "disconnected")

    def test_trusted_fingerprint_session(self):
        self.client.connect(
            "127.0.0.1", self.relay.port, "secret", self.relay.fingerprint.upper()
        )
        self.assertEqual(self.wait_event("joined")["followers"], 1)
        self.assertEqual(self.client.state, client_module.ConnectionState.CONNECTED)
        # The client announced itself as a leader on the channel.
        self.assertEqual(
            self.relay.received.get(timeout=5),
            {"type": "protocol_version", "version": 2},
        )
        self.assertEqual(
            self.relay.received.get(timeout=5),
            {"type": "join", "channel": "secret", "connection_type": "master"},
        )
        # Messages of the controlled computer.
        self.relay.send(type="speak", sequence=["File", ["IndexCommand", {"index": 3}]])
        self.relay.send(type="tone", hz=880, length=30)
        self.relay.send(type="display", cells=[0x47, 0x01])
        self.assertEqual(self.wait_event("speak")["text"], "File")
        self.assertEqual(self.wait_event("tone")["hz"], 880.0)
        self.assertEqual(self.wait_event("display")["cells"], [0x47, 0x01])
        # Keys and braille info sent by the bnote.
        self.client.send_key(0x41, False, True)
        self.client.send_braille_info("bnote", 32)
        self.client.send_braille_script("braille_scrollForward")
        self.assertEqual(
            self.relay.received.get(timeout=5),
            {
                "type": "key",
                "vk_code": 0x41,
                "extended": False,
                "pressed": True,
                "scan_code": None,
            },
        )
        self.assertEqual(
            self.relay.received.get(timeout=5),
            {"type": "set_braille_info", "name": "bnote", "numCells": 32},
        )
        script = self.relay.received.get(timeout=5)
        self.assertEqual(script["type"], "braille_input")
        self.assertEqual(
            script["scriptPath"],
            ["globalCommands", "GlobalCommands", "braille_scrollForward"],
        )
        self.client.disconnect()
        self.assertEqual(self.client.state, client_module.ConnectionState.DISCONNECTED)

    def test_send_when_disconnected_is_dropped(self):
        self.assertFalse(self.client.send_key(0x41))

    def test_connection_refused_retries(self):
        closed = socket.socket()
        closed.bind(("127.0.0.1", 0))
        port = closed.getsockname()[1]
        closed.close()
        self.client.RECONNECT_DELAY = 0.2
        self.client.connect("127.0.0.1", port, "secret")
        self.assertEqual(
            self.wait_event("error")["reason"], client_module.ERROR_CONNECTION
        )
        self.assertEqual(self.client.state, client_module.ConnectionState.CONNECTING)


if __name__ == "__main__":
    unittest.main()
