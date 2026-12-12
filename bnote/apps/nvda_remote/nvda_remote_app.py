"""
bnote project
Date : 2026-12-12
Licence : Ce fichier est libre de droit. Vous pouvez le modifier et le redistribuer à votre guise.

NVDA Remote application.

Control a computer from the bnote with the "remote control" function of NVDA (NVDA Remote):
 - the bnote joins a channel of a NVDA Remote relay server in leader mode,
 - in "remote mode" the keys of the bnote are sent to the controlled computer (the 4 keys of the right bloc
   are the arrows of Windows, the braille keyboard types the text, the bramigraphs are the special keys),
 - the speech, the tones, the sounds and the braille of NVDA of the controlled computer are received,
 - in "local mode" the bnote works as usual (menu, settings), the connection stays open.
The keys up + down of the left bloc switch between the local mode and the remote mode.
"""

from bnote.apps.bnote_app import BnoteApp, FunctionId
from bnote.apps.nvda_remote import nvda_remote_keys as remote_keys
from bnote.apps.nvda_remote.nvda_remote_client import (
    ERROR_CONNECTION,
    ERROR_NVDA_NOT_CONNECTED,
    ERROR_VERSION_MISMATCH,
    NvdaRemoteClient,
    ConnectionState,
    parse_address,
)
from bnote.apps.nvda_remote.nvda_remote_sounds import NVDA_SOUNDS, SoundPlayer
from bnote.stm32.braille_device_characteristics import braille_device_characteristics
from bnote.tools.keyboard import Keyboard
from bnote.tools.settings import Settings
from bnote.tools.speech_wrapper import speak, stop as stop_speech
from bnote.tools.volume import Volume
import bnote.ui as ui

# Set up the logger for this file
from bnote.debug.colored_log import ColoredLogger, NVDA_REMOTE_APP_LOG

log = ColoredLogger(__name__)
log.setLevel(NVDA_REMOTE_APP_LOG)

# Modifiers of the bnote that exist on a PC keyboard.
PC_MODIFIERS = (
    Keyboard.BrailleModifier.BRAILLE_FLAG_SHIFT
    | Keyboard.BrailleModifier.BRAILLE_FLAG_CTRL
    | Keyboard.BrailleModifier.BRAILLE_FLAG_ALT
)


class NvdaRemoteApp(BnoteApp):
    """
    Control a computer with NVDA Remote.
    """

    def __init__(self, put_in_function_queue):
        """
        Class construtor
        :param put_in_function_queue:  (for multi-threading) queue of functions ask to bnote Internal class
        """
        super().__init__(put_in_function_queue)
        # The client works in its own thread, its events are given to the main thread by the function queue.
        self._client = NvdaRemoteClient(self._on_client_event)
        self._sound_player = SoundPlayer(lambda: Volume.get_volume("speech"))
        # True when the application is the current application.
        self._focused = False
        # True when the keys are sent to the controlled computer.
        self._remote_mode = False
        # Last braille of the controlled computer, (text, dots) or None.
        self._remote_braille = None
        # To say only once that the connection fails.
        self._connection_error_said = False
        self._followers = 0
        self._menu = self.__create_menu()
        self.set_data_line()

    # --------------------
    # Settings.
    @staticmethod
    def _settings():
        return Settings().data["nvda_remote"]

    def _is_configured(self):
        host, _port = parse_address(self._settings()["server"])
        return bool(host and self._settings()["key"].strip())

    # --------------------
    # Menu.
    def __create_menu(self):
        connected = self._client.state != ConnectionState.DISCONNECTED
        items = []
        if connected:
            items.append(
                ui.UiMenuItem(name=_("&disconnect"), action=self._exec_disconnect)
            )
        else:
            items.append(ui.UiMenuItem(name=_("&connect"), action=self._exec_connect))
        items.append(
            ui.UiMenuItem(
                name=(_("&local mode") if self._remote_mode else _("&remote control")),
                action=self._exec_toggle_mode,
                shortcut_modifier=Keyboard.BrailleModifier.BRAILLE_FLAG_NONE,
                shortcut_key=Keyboard.BrailleFunction.BRAMIGRAPH_F12,
            )
        )
        items.append(ui.UiMenuItem(name=_("&state"), action=self._exec_state))
        items.append(ui.UiMenuItem(name=_("s&ettings"), action=self._exec_settings))
        return ui.UiMenuBar(name=_("nvda remote"), is_root=True, menu_item_list=items)

    def translate_ui(self):
        """
        Do the translation according to the current translation
        """
        self._in_menu = False
        self._menu = self.__create_menu()
        self.set_data_line()

    def _update_menu_items(self):
        """
        The menu depends on the state of the connection and on the mode.
        """
        self._menu = self.__create_menu()

    def rebuild_document(self):
        self.set_data_line()

    def refresh_document(self):
        self.set_data_line()

    def on_enter(self):
        """
        The application becomes the current application.
        """
        self._focused = True
        state = self._client.state
        if state == ConnectionState.DISCONNECTED:
            if not self._is_configured():
                # First use: ask the server and the key.
                self._exec_settings()
            elif self._settings()["auto_connect"]:
                self._connect()
        elif state == ConnectionState.CONNECTED and self._followers > 0:
            self._set_remote_mode(True)
        self.set_data_line()

    def on_leave(self):
        """
        Another application becomes the current application: the connection stays open, but the keys,
        the speech, the sounds and the braille of the controlled computer are no more used.
        """
        self._focused = False
        self._remote_mode = False
        self._sound_player.stop()

    def shutdown(self, focused):
        self._client.disconnect()
        self._sound_player.close()

    # --------------------
    # Connection.
    def _connect(self):
        host, port = parse_address(self._settings()["server"])
        key = self._settings()["key"].strip()
        if not host or not key:
            return self._exec_settings()
        self._connection_error_said = False
        self._client.connect(
            host, port, key, self._settings().get("trusted_fingerprint", "")
        )
        speak(_("connecting"))
        self.set_data_line()

    def _exec_connect(self):
        self._connect()

    def _exec_disconnect(self):
        self._remote_mode = False
        self._client.disconnect()
        self._followers = 0
        self._remote_braille = None
        speak(_("disconnected"))
        self.set_data_line()

    def _send_braille_info(self):
        """Tell NVDA the size of the braille display of the bnote."""
        cells = braille_device_characteristics.get_braille_display_length() or 0
        self._client.send_braille_info("bnote", cells)

    # --------------------
    # Local mode / remote mode.
    def _exec_toggle_mode(self):
        self._set_remote_mode(not self._remote_mode)

    def _set_remote_mode(self, enabled):
        if enabled == self._remote_mode:
            return
        if enabled:
            if self._client.state != ConnectionState.CONNECTED:
                speak(_("not connected"))
                return
            self._remote_mode = True
            self._remote_braille = None
            self._send_braille_info()
            speak(_("remote control"))
        else:
            self._remote_mode = False
            self._sound_player.stop()
            speak(_("local mode"))
        self.set_data_line()

    # --------------------
    # Events of the client (network thread).
    def _on_client_event(self, event, **data):
        # Do nothing here but giving the event to the main thread. Without the "app" parameter the function is
        # given only to the current application: nothing to do for the events when it is not the case.
        self._put_in_function_queue(
            FunctionId.FUNCTION_NVDA_REMOTE_EVENT, event=event, data=data
        )

    def input_function(self, *args, **kwargs) -> bool:
        """
        Call when function is not treated by base class of this class.
        :param args[0]: The function id
        :param kwargs:
        :return: True if function treated.
        """
        function_id = args[0] if args else None
        if function_id == FunctionId.FUNCTION_NVDA_REMOTE_EVENT:
            self._on_event(kwargs["event"], kwargs["data"])
            return True
        return super().input_function(*args, **kwargs)

    def _on_event(self, event, data):
        """Treat an event of the client in the main thread."""
        log.info(f"{event=} {data=}")
        sound_enabled = self._remote_mode and self._settings()["sound"]
        if event == "state":
            self._on_state(data["state"])
        elif event == "joined":
            self._followers = data["followers"]
            self._send_braille_info()
            if self._followers:
                speak(_("connected"))
                if self._focused:
                    self._set_remote_mode(True)
            else:
                speak(_("connected, waiting for a computer to control"))
        elif event == "followers":
            previous, self._followers = self._followers, data["followers"]
            if previous == 0 and self._followers > 0:
                self._send_braille_info()
                speak(_("computer to control available"))
                if self._focused:
                    self._set_remote_mode(True)
            elif self._followers == 0:
                self._remote_mode = False
                speak(_("no more computer to control"))
        elif event == "speak":
            if sound_enabled:
                speak(data["text"], purge_before_speak=False)
        elif event == "cancel":
            if sound_enabled:
                stop_speech()
        elif event == "tone":
            if sound_enabled:
                self._sound_player.play_beep(
                    data["hz"], data["length"], data["left"], data["right"]
                )
        elif event == "wave":
            if sound_enabled:
                self._sound_player.play_wave_file(data["file_name"])
        elif event == "display":
            if self._remote_mode and self._settings()["braille"]:
                self._set_remote_braille(data["cells"])
        elif event == "error":
            self._on_error(data["reason"])
        elif event == "certificate":
            self._ask_trust_certificate(data["fingerprint"])
        if event not in ("speak", "cancel", "tone", "wave"):
            self.set_data_line()

    def _on_state(self, state):
        if state == ConnectionState.CONNECTED.value:
            self._connection_error_said = False
        elif state == ConnectionState.CONNECTING.value:
            # Lost connection, the client tries to reconnect.
            if self._remote_mode or self._followers:
                speak(_("connection lost"))
            self._remote_mode = False
            self._followers = 0
        elif state == ConnectionState.DISCONNECTED.value:
            self._remote_mode = False
            self._followers = 0

    def _on_error(self, reason):
        if reason == ERROR_CONNECTION:
            if not self._connection_error_said:
                self._connection_error_said = True
                speak(_("unable to connect to the server, new try in a few seconds"))
        elif reason == ERROR_NVDA_NOT_CONNECTED:
            speak(_("no NVDA connected on this channel"))
        elif reason == ERROR_VERSION_MISMATCH:
            speak(_("the version of the server is not supported"))
        else:
            speak(_("server error"))

    def _ask_trust_certificate(self, fingerprint):
        if not self._focused:
            return
        self._current_dialog = ui.UiMessageDialogBox(
            name=_("security"),
            message=_("the certificate of the server is not trusted, fingerprint ")
            + fingerprint
            + _(". Trust this server?"),
            buttons=[
                ui.UiButton(
                    name=_("&yes"),
                    action=self._exec_trust_certificate,
                    action_param={"fingerprint": fingerprint},
                ),
                ui.UiButton(name=_("&no"), action=self._exec_cancel_dialog),
            ],
            action_cancelable=self._exec_cancel_dialog,
        )

    def _exec_trust_certificate(self, fingerprint):
        self._settings()["trusted_fingerprint"] = fingerprint
        Settings().save()
        self._connect()

    def _set_remote_braille(self, cells):
        dots = "".join(chr(0x2800 + (cell & 0xFF)) for cell in cells)
        self._remote_braille = dots

    # --------------------
    # Dialog boxes.
    def _exec_state(self):
        self._current_dialog = ui.UiInfoDialogBox(
            message=self._status_text(), action=self._exec_cancel_dialog
        )

    def _exec_settings(self, values=None):
        settings = dict(self._settings())
        if values:
            settings.update(values)
        layouts = remote_keys.LAYOUTS
        layout = settings["layout"] if settings["layout"] in layouts else layouts[0]
        self._current_dialog = ui.UiDialogBox(
            name=_("nvda remote settings"),
            item_list=[
                ui.UiEditBox(name=_("ser&ver"), value=("server", settings["server"])),
                ui.UiEditBox(name=_("&key"), value=("key", settings["key"])),
                ui.UiCheckBox(name=_("&sound"), value=("sound", settings["sound"])),
                ui.UiCheckBox(
                    name=_("&braille"), value=("braille", settings["braille"])
                ),
                ui.UiListBox(
                    name=_("keyboard &layout of the computer"),
                    value=("layout", self._layout_names()),
                    current_index=layouts.index(layout),
                ),
                ui.UiCheckBox(
                    name=_("connect &automatically"),
                    value=("auto_connect", settings["auto_connect"]),
                ),
                ui.UiButton(name=_("&ok"), action=self._exec_valid_settings),
                ui.UiButton(name=_("&cancel"), action=self._exec_cancel_dialog),
            ],
            action_cancelable=self._exec_cancel_dialog,
        )

    @staticmethod
    def _layout_names():
        """Names of the keyboard layouts of the computer, in the order of remote_keys.LAYOUTS."""
        return [_("french (azerty)"), _("english (qwerty)")]

    def _exec_valid_settings(self):
        values = self._current_dialog.get_values()
        values["layout"] = remote_keys.LAYOUTS[
            self._layout_names().index(values["layout"])
        ]
        host, _port = parse_address(values["server"])
        if not host or not values["key"].strip():
            self._current_dialog = ui.UiInfoDialogBox(
                message=_("the server and the key are required"),
                action=self._exec_settings,
                action_param={"values": values},
            )
            return
        old = self._settings()
        if values["server"] != old["server"] or values["key"] != old["key"]:
            # A trusted certificate belongs to a server.
            values["trusted_fingerprint"] = ""
        old.update(values)
        old["server"] = old["server"].strip()
        old["key"] = old["key"].strip()
        Settings().save()
        if self._client.state != ConnectionState.DISCONNECTED:
            # Use the new parameters.
            self._connect()
        elif old["auto_connect"] and self._focused:
            self._connect()

    # --------------------
    # Key event functions.
    def input_command(self, data, modifier, key_id) -> bool:
        """
        Does what is expected for this command key.
        :param data: ?
        :param modifier: bits field (see Keyboard.BrailleModifier)
        :param key_id: (see Keyboard.KeyId)
        :return: True if command treated, otherwise False
        """
        if key_id == Keyboard.KeyId.KEY_NONE:
            # Ignore keys up event.
            return False
        log.info("key_id={}".format(key_id))
        if not self.in_menu_or_in_dialog():
            if key_id == Keyboard.KeyId.KEY_AUTOSCROLL and modifier == 0:
                # Left bloc, key up + key down (KEY_AUTOSCROLL, used only by the editors) switches between
                # the local mode and the remote mode.
                self._set_remote_mode(not self._remote_mode)
                return True
            if self._remote_mode and self._remote_command(modifier, key_id):
                return True
        # Pass the command to DialogBox / Menu / BrailleDisplay
        done = super().input_command(data, modifier, key_id)
        if not done:
            # Decoding key command for braille display line.
            done = self._braille_display.input_command(modifier, key_id)
        return done

    def _send_keys(self, events):
        for vk_code, extended, pressed in events:
            self._client.send_key(vk_code, extended, pressed)

    def _remote_command(self, modifier, key_id):
        """
        Hardware key in remote mode. The menu key and the applications key keep their function.
        :return: True if the key is treated.
        """
        if key_id in (Keyboard.KeyId.KEY_MENU, Keyboard.KeyId.KEY_APPLICATIONS):
            return False
        if key_id in (Keyboard.KeyId.KEY_FORWARD, Keyboard.KeyId.KEY_BACKWARD):
            if not self._settings()["braille"]:
                return False
            script = (
                "braille_scrollForward"
                if key_id == Keyboard.KeyId.KEY_FORWARD
                else "braille_scrollBack"
            )
            self._client.send_braille_script(script)
            return True
        events = remote_keys.command_to_keys(key_id.name, modifier & PC_MODIFIERS)
        if events:
            self._send_keys(events)
            return True
        return False

    def input_character(self, modifier, character, data) -> bool:
        """
        Do what needs to be done for this braille modifier and character.
        :param modifier: bits field (see Keyboard.BrailleModifier)
        :param character: unicode char
        :param data: brut braille comb. for advanced treatment
        :return: True if command treated, otherwise False
        """
        log.info(f"{modifier=} {character=}")
        if self._remote_mode and not self.in_menu_or_in_dialog():
            if (
                modifier == Keyboard.BrailleModifier.BRAILLE_FLAG_ALT
                and character == chr(0)
            ):
                # Double Alt bramigraph key: Alt alone.
                events = remote_keys.key_tap(remote_keys.VK_MENU)
            else:
                events = remote_keys.character_to_keys(
                    character, modifier & PC_MODIFIERS, self._settings()["layout"]
                )
            if events:
                self._send_keys(events)
            else:
                log.warning(f"character not sent: {character!r}")
                self._sound_player.play_tones(NVDA_SOUNDS["texterror"])
            return True
        return super().input_character(modifier, character, data)

    def input_bramigraph(self, modifier, bramigraph) -> bool:
        """
        Do what needs to be done for this modifier and bramigraph.
        :param modifier: bits field (see Keyboard.BrailleModifier)
        :param bramigraph: braille function (see Keyboard.BrailleFunction)
        :return: True if command treated, otherwise False
        """
        log.info("modifier={} bramigraph={}".format(modifier, bramigraph))
        if self._remote_mode and not self.in_menu_or_in_dialog():
            events = remote_keys.bramigraph_to_keys(
                bramigraph.name, modifier & PC_MODIFIERS
            )
            if events:
                self._send_keys(events)
                return True
            # Caps lock, modifiers latches... are not keys of the remote computer.
            return False
        return super().input_bramigraph(modifier, bramigraph)

    def input_interactive(self, modifier, position, key_type) -> bool:
        """
        Do what needs to be done for this modifier and cursor routine event.
        :param modifier: bits field (see Keyboard.BrailleModifier)
        :param position: index of key (based 1)
        :param key_type: see Keyboard.InteractiveKeyType
        :return: True if command treated, otherwise False
        """
        log.info(f"{modifier=} {position=} {key_type=}")
        if (
            self._remote_mode
            and self._settings()["braille"]
            and not self.in_menu_or_in_dialog()
        ):
            if key_type == Keyboard.InteractiveKeyType.CLIC:
                # Cursor routing: "routingIndex" is the name used by the oldest NVDA versions.
                self._client.send_braille_script(
                    "braille_routeTo",
                    routingIndex=position - 1,
                    cellIndexes=[position - 1],
                )
            return True
        return super().input_interactive(modifier, position, key_type)

    # --------------------
    # Braille display.
    def _status_text(self):
        state = self._client.state
        if state == ConnectionState.DISCONNECTED:
            text = _("not connected")
        elif state == ConnectionState.CONNECTING:
            text = _("connecting")
        elif self._remote_mode:
            text = _("connected, remote control")
        elif self._followers:
            text = _(
                "connected, local mode, press up + down of the left bloc to control the computer"
            )
        else:
            text = _("connected, waiting for a computer to control")
        return _("nvda remote") + ": " + text

    def set_data_line(self):
        """
        Construct the braille display line: the braille of the controlled computer in remote mode,
        otherwise the state of the connection.
        :return: None (self._braille_display.set_data_line is done)
        """
        if (
            self._remote_mode
            and self._remote_braille is not None
            and self._settings()["braille"]
        ):
            dots = self._remote_braille
            self._braille_display.set_data_line(dots, dots, "⠀" * len(dots), 0)
            return
        text = self._status_text()
        braille_static = BnoteApp.lou.to_dots_8(text)
        braille_blinking = "⠀" * len(braille_static)
        self._braille_display.set_data_line(text, braille_static, braille_blinking, 0)
