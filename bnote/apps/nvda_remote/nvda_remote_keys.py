"""
bnote project
Date : 2026-12-12
Licence : This file is free of rights. You can modify and redistribute it as you wish.

Conversion of bnote keys to the Windows keys sent to NVDA Remote.

NVDA Remote sends keys as Windows virtual key codes (vk_code), with the "extended" flag
and the pressed / released state. There is no way to send a unicode character: a character
is typed with the virtual key that produces it in the keyboard layout of the remote computer.
That is why the layout of the remote computer must be known ("fr" AZERTY or "us" QWERTY).

This module has no dependency on the other bnote modules, so that it can be tested alone.
The functions return a list of (vk_code, extended, pressed) to send in this order.
"""

# Windows virtual key codes.
VK_BACK = 0x08
VK_TAB = 0x09
VK_RETURN = 0x0D
VK_SHIFT = 0x10
VK_CONTROL = 0x11
VK_MENU = 0x12  # The Alt key.
VK_PAUSE = 0x13
VK_CAPITAL = 0x14
VK_ESCAPE = 0x1B
VK_SPACE = 0x20
VK_PRIOR = 0x21
VK_NEXT = 0x22
VK_END = 0x23
VK_HOME = 0x24
VK_LEFT = 0x25
VK_UP = 0x26
VK_RIGHT = 0x27
VK_DOWN = 0x28
VK_SNAPSHOT = 0x2C
VK_INSERT = 0x2D
VK_DELETE = 0x2E
VK_LWIN = 0x5B
VK_APPS = 0x5D
VK_NUMPAD0 = 0x60
VK_MULTIPLY = 0x6A
VK_ADD = 0x6B
VK_SUBTRACT = 0x6D
VK_DECIMAL = 0x6E
VK_DIVIDE = 0x6F
VK_F1 = 0x70
VK_NUMLOCK = 0x90
VK_RMENU = 0xA5  # Right Alt, AltGr on european layouts.
VK_OEM_1 = 0xBA
VK_OEM_PLUS = 0xBB
VK_OEM_COMMA = 0xBC
VK_OEM_MINUS = 0xBD
VK_OEM_PERIOD = 0xBE
VK_OEM_2 = 0xBF
VK_OEM_3 = 0xC0
VK_OEM_4 = 0xDB
VK_OEM_5 = 0xDC
VK_OEM_6 = 0xDD
VK_OEM_7 = 0xDE
VK_OEM_8 = 0xDF
VK_OEM_102 = 0xE2

# Keys that Windows sends with the "extended" flag.
EXTENDED_KEYS = frozenset(
    (
        VK_PRIOR,
        VK_NEXT,
        VK_END,
        VK_HOME,
        VK_LEFT,
        VK_UP,
        VK_RIGHT,
        VK_DOWN,
        VK_SNAPSHOT,
        VK_INSERT,
        VK_DELETE,
        VK_LWIN,
        VK_APPS,
        VK_DIVIDE,
        VK_NUMLOCK,
        VK_RMENU,
    )
)

# Modifier flags (same values as Keyboard.BrailleModifier of bnote).
FLAG_SHIFT = 0x01
FLAG_CTRL = 0x02
FLAG_ALT = 0x04
FLAG_WIN = 0x08

# Modifiers VK in the order they are pressed.
_MODIFIERS = (
    (FLAG_WIN, VK_LWIN),
    (FLAG_CTRL, VK_CONTROL),
    (FLAG_ALT, VK_MENU),
    (FLAG_SHIFT, VK_SHIFT),
)

LAYOUT_FR = "fr"
LAYOUT_US = "us"
LAYOUTS = (LAYOUT_FR, LAYOUT_US)

# A "stroke" is (vk_code, shift, altgr).
# Letters A-Z and digits keep the same virtual key in all layouts, but on AZERTY the digits need shift.
# The virtual key of a letter is the code of the upper case letter (VK_A = 0x41).
_LETTERS = {
    chr(code): (code - 0x20, False, False) for code in range(ord("a"), ord("z") + 1)
}

_US_STROKES = {
    **_LETTERS,
    **{str(n): (0x30 + n, False, False) for n in range(10)},
    **{symbol: (0x30 + n, True, False) for n, symbol in enumerate(")!@#$%^&*(")},
    " ": (VK_SPACE, False, False),
    ";": (VK_OEM_1, False, False),
    ":": (VK_OEM_1, True, False),
    "=": (VK_OEM_PLUS, False, False),
    "+": (VK_OEM_PLUS, True, False),
    ",": (VK_OEM_COMMA, False, False),
    "<": (VK_OEM_COMMA, True, False),
    "-": (VK_OEM_MINUS, False, False),
    "_": (VK_OEM_MINUS, True, False),
    ".": (VK_OEM_PERIOD, False, False),
    ">": (VK_OEM_PERIOD, True, False),
    "/": (VK_OEM_2, False, False),
    "?": (VK_OEM_2, True, False),
    "`": (VK_OEM_3, False, False),
    "~": (VK_OEM_3, True, False),
    "[": (VK_OEM_4, False, False),
    "{": (VK_OEM_4, True, False),
    "\\": (VK_OEM_5, False, False),
    "|": (VK_OEM_5, True, False),
    "]": (VK_OEM_6, False, False),
    "}": (VK_OEM_6, True, False),
    "'": (VK_OEM_7, False, False),
    '"': (VK_OEM_7, True, False),
}

# French (AZERTY) layout of Windows. The digits row gives symbols without shift.
_FR_STROKES = {
    **_LETTERS,
    " ": (VK_SPACE, False, False),
    # Digits row: unshifted symbols, shifted digits.
    **{str(n): (0x30 + n, True, False) for n in range(10)},
    "&": (0x31, False, False),
    "é": (0x32, False, False),
    '"': (0x33, False, False),
    "'": (0x34, False, False),
    "(": (0x35, False, False),
    "-": (0x36, False, False),
    "è": (0x37, False, False),
    "_": (0x38, False, False),
    "ç": (0x39, False, False),
    "à": (0x30, False, False),
    ")": (VK_OEM_4, False, False),
    "°": (VK_OEM_4, True, False),
    "=": (VK_OEM_PLUS, False, False),
    "+": (VK_OEM_PLUS, True, False),
    # Right of the digits row.
    "$": (VK_OEM_1, False, False),
    "£": (VK_OEM_1, True, False),
    "ù": (VK_OEM_3, False, False),
    "%": (VK_OEM_3, True, False),
    "*": (VK_OEM_5, False, False),
    "µ": (VK_OEM_5, True, False),
    # Bottom row.
    "<": (VK_OEM_102, False, False),
    ">": (VK_OEM_102, True, False),
    ",": (VK_OEM_COMMA, False, False),
    "?": (VK_OEM_COMMA, True, False),
    ";": (VK_OEM_PERIOD, False, False),
    ".": (VK_OEM_PERIOD, True, False),
    ":": (VK_OEM_2, False, False),
    "/": (VK_OEM_2, True, False),
    "!": (VK_OEM_8, False, False),
    "§": (VK_OEM_8, True, False),
    # With AltGr.
    "~": (0x32, False, True),
    "#": (0x33, False, True),
    "{": (0x34, False, True),
    "[": (0x35, False, True),
    "|": (0x36, False, True),
    "`": (0x37, False, True),
    "\\": (0x38, False, True),
    "^": (0x39, False, True),
    "@": (0x30, False, True),
    "]": (VK_OEM_4, False, True),
    "}": (VK_OEM_PLUS, False, True),
    "€": (ord("E"), False, True),
}

_STROKES = {LAYOUT_US: _US_STROKES, LAYOUT_FR: _FR_STROKES}


def _press(vk_code):
    return (vk_code, vk_code in EXTENDED_KEYS, True)


def _release(vk_code):
    return (vk_code, vk_code in EXTENDED_KEYS, False)


def key_tap(vk_code):
    """Press then release one key."""
    return [_press(vk_code), _release(vk_code)]


def _with_modifiers(modifier, events):
    """Surround events by the press / release of the modifiers (bnote modifier flags)."""
    pressed = [vk for flag, vk in _MODIFIERS if modifier & flag]
    return (
        [_press(vk) for vk in pressed]
        + events
        + [_release(vk) for vk in reversed(pressed)]
    )


def with_insert(events):
    """Keys sent with the Insert key held (the NVDA key)."""
    return [_press(VK_INSERT)] + list(events) + [_release(VK_INSERT)]


def character_to_keys(character, modifier=0, layout=LAYOUT_FR):
    """
    Keys to type a character, with the bnote modifiers (control, alt, shift).
    Returns an empty list if the character does not exist in this layout.
    """
    if not character:
        return []
    strokes = _STROKES.get(layout, _FR_STROKES)
    stroke = strokes.get(character)
    if stroke is None:
        # Upper case ASCII letters only: shift + é is not É on all layouts.
        stroke = (
            strokes.get(character.lower())
            if character.isascii() and character.isalpha()
            else None
        )
        if stroke is None:
            return []
        stroke = (stroke[0], True, stroke[2])
    vk_code, shift, altgr = stroke
    extra_shift = bool(modifier & FLAG_SHIFT)
    if extra_shift:
        shift = True
    inner_modifier = modifier & ~FLAG_SHIFT
    events = key_tap(vk_code)
    if altgr:
        events = (
            [_press(VK_CONTROL), _press(VK_MENU)]
            + events
            + [
                _release(VK_MENU),
                _release(VK_CONTROL),
            ]
        )
    if shift:
        events = [_press(VK_SHIFT)] + events + [_release(VK_SHIFT)]
    return _with_modifiers(inner_modifier, events)


# Keys of the bnote bramigraphs (name of Keyboard.BrailleFunction members) -> virtual key.
BRAMIGRAPH_TO_VK = {
    "BRAMIGRAPH_ESCAPE": VK_ESCAPE,
    "BRAMIGRAPH_TAB": VK_TAB,
    "BRAMIGRAPH_NUMPAD_RETURN": VK_RETURN,
    "BRAMIGRAPH_HOME": VK_HOME,
    "BRAMIGRAPH_END": VK_END,
    "BRAMIGRAPH_PRIOR": VK_PRIOR,
    "BRAMIGRAPH_NEXT": VK_NEXT,
    "BRAMIGRAPH_LEFT": VK_LEFT,
    "BRAMIGRAPH_RIGHT": VK_RIGHT,
    "BRAMIGRAPH_UP": VK_UP,
    "BRAMIGRAPH_DOWN": VK_DOWN,
    "BRAMIGRAPH_INSERT": VK_INSERT,
    "BRAMIGRAPH_DELETE": VK_DELETE,
    "BRAMIGRAPH_NUMPAD0": VK_NUMPAD0,
    "BRAMIGRAPH_NUMPAD1": VK_NUMPAD0 + 1,
    "BRAMIGRAPH_NUMPAD2": VK_NUMPAD0 + 2,
    "BRAMIGRAPH_NUMPAD3": VK_NUMPAD0 + 3,
    "BRAMIGRAPH_NUMPAD4": VK_NUMPAD0 + 4,
    "BRAMIGRAPH_NUMPAD5": VK_NUMPAD0 + 5,
    "BRAMIGRAPH_NUMPAD6": VK_NUMPAD0 + 6,
    "BRAMIGRAPH_NUMPAD7": VK_NUMPAD0 + 7,
    "BRAMIGRAPH_NUMPAD8": VK_NUMPAD0 + 8,
    "BRAMIGRAPH_NUMPAD9": VK_NUMPAD0 + 9,
    "BRAMIGRAPH_NUMPAD_COMMA": VK_DECIMAL,
    "BRAMIGRAPH_NUMPAD_DIVIDE": VK_DIVIDE,
    "BRAMIGRAPH_NUMPAD_MULTIPLY": VK_MULTIPLY,
    "BRAMIGRAPH_NUMPAD_SUBSTRACT": VK_SUBTRACT,
    "BRAMIGRAPH_NUMPAD_ADD": VK_ADD,
    "BRAMIGRAPH_F1": VK_F1,
    "BRAMIGRAPH_F2": VK_F1 + 1,
    "BRAMIGRAPH_F3": VK_F1 + 2,
    "BRAMIGRAPH_F4": VK_F1 + 3,
    "BRAMIGRAPH_F5": VK_F1 + 4,
    "BRAMIGRAPH_F6": VK_F1 + 5,
    "BRAMIGRAPH_F7": VK_F1 + 6,
    "BRAMIGRAPH_F8": VK_F1 + 7,
    "BRAMIGRAPH_F9": VK_F1 + 8,
    "BRAMIGRAPH_F10": VK_F1 + 9,
    "BRAMIGRAPH_F11": VK_F1 + 10,
    "BRAMIGRAPH_F12": VK_F1 + 11,
    "BRAMIGRAPH_APPS": VK_APPS,
    "BRAMIGRAPH_SIMPLE_BACKSPACE": VK_BACK,
    "BRAMIGRAPH_SIMPLE_SPACE": VK_SPACE,
    "BRAMIGRAPH_SIMPLE_RETURN": VK_RETURN,
    "BRAMIGRAPH_PRINT_SCREEN": VK_SNAPSHOT,
    "BRAMIGRAPH_BREAK": VK_PAUSE,
    # Alt alone (bramigraph "menu") is a tap of the Alt key on the remote computer.
    "BRAMIGRAPH_MENU": VK_MENU,
    # Windows key alone (start menu).
    "BRAMIGRAPH_LWIN": VK_LWIN,
}


def bramigraph_to_keys(bramigraph_name, modifier=0):
    """
    Keys for a bramigraph (name of the Keyboard.BrailleFunction member), with the bnote modifiers.
    Shift+Tab is sent as Shift down, Tab, Shift up. Returns [] if this bramigraph is not a key.
    """
    if bramigraph_name == "BRAMIGRAPH_SHIFT_TAB":
        return _with_modifiers(modifier | FLAG_SHIFT, key_tap(VK_TAB))
    vk_code = BRAMIGRAPH_TO_VK.get(bramigraph_name)
    if vk_code is None:
        return []
    # Do not press Alt (or the Windows key) twice if it is already in the modifiers.
    if vk_code == VK_MENU:
        modifier &= ~FLAG_ALT
    elif vk_code == VK_LWIN:
        modifier &= ~FLAG_WIN
    return _with_modifiers(modifier, key_tap(vk_code))


# Hardware keys of the right bloc (name of the Keyboard.KeyId member) -> virtual key.
COMMAND_TO_VK = {
    "KEY_CARET_UP": VK_UP,
    "KEY_CARET_DOWN": VK_DOWN,
    "KEY_CARET_LEFT": VK_LEFT,
    "KEY_CARET_RIGHT": VK_RIGHT,
}
# Combinations of the right bloc: (modifier flags added, virtual key).
COMMAND_COMBINATIONS = {
    "KEY_START_DOC": (FLAG_CTRL, VK_HOME),
    "KEY_END_DOC": (FLAG_CTRL, VK_END),
}


def command_to_keys(key_name, modifier=0):
    """
    Keys for a hardware command key (name of the Keyboard.KeyId member).
    The 4 keys of the pad of the right bloc are the arrows of the keyboard Windows.
    Returns [] if the key is not forwarded.
    """
    vk_code = COMMAND_TO_VK.get(key_name)
    if vk_code is not None:
        return _with_modifiers(modifier, key_tap(vk_code))
    combination = COMMAND_COMBINATIONS.get(key_name)
    if combination is not None:
        return _with_modifiers(modifier | combination[0], key_tap(combination[1]))
    return []
