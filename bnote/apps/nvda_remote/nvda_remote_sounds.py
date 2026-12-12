"""
bnote project
Date : 2026-12-12
Licence : Ce fichier est libre de droit. Vous pouvez le modifier et le redistribuer à votre guise.

Sounds of NVDA Remote.

NVDA Remote does not send audio. It sends:
 - tones (frequency, duration, left and right volume): generated here,
 - the name of a wave file of the remote computer (NVDA sounds like browseMode.wav). The file is not
   available on the bnote, so a short sound of the same family is generated from the name of the file.

The synthesis (wave files) has no dependency on the other bnote modules.
The playing (SoundPlayer) uses vlc like the other applications of the bnote.
"""

import logging
import math
import ntpath
import os
import shutil
import struct
import tempfile
import threading
import wave

log = logging.getLogger(__name__)

SAMPLE_RATE = 22050
MAX_TONE_LENGTH_MS = 2000
MIN_HZ = 20
MAX_HZ = 10000

# Sounds of NVDA by name of file (without extension): list of (frequency Hz, duration ms), 0 Hz is a silence.
NVDA_SOUNDS = {
    "start": [(523, 70), (659, 70), (784, 120)],
    "exit": [(784, 70), (659, 70), (523, 120)],
    "browsemode": [(660, 60), (990, 90)],
    "focusmode": [(990, 60), (660, 90)],
    "error": [(180, 220)],
    "texterror": [(300, 80), (0, 30), (300, 80)],
    "connected": [(600, 60), (800, 60), (1000, 100)],
    "disconnected": [(1000, 60), (800, 60), (600, 100)],
    "controlling": [(700, 60), (900, 100)],
    "controlled": [(900, 60), (700, 100)],
    "clipboardpush": [(1200, 50), (1500, 50)],
    "clipboardreceive": [(1500, 50), (1200, 50)],
    "suggestionsopened": [(900, 60)],
    "suggestionsclosed": [(700, 60)],
    "screencurtainon": [(500, 100), (400, 140)],
    "screencurtainoff": [(400, 100), (500, 140)],
}
# Sound for a file that is not known (add-ons of NVDA...).
DEFAULT_SOUND = [(800, 50)]


def sound_for_wave_file(file_name):
    """
    The sound (list of (hz, ms)) that replaces a wave file of the remote computer.
    The path is a path of Windows (C:\\...\\waves\\browseMode.wav), the name is searched without case.
    """
    base = ntpath.basename(file_name or "")
    name = os.path.splitext(base)[0].lower()
    return NVDA_SOUNDS.get(name, DEFAULT_SOUND)


def _clamp(value, low, high):
    return max(low, min(high, value))


def write_tones(path, tones, left=50, right=50):
    """
    Write a stereo wave file with a sequence of tones.
    :param path: file to write
    :param tones: list of (frequency Hz, duration ms)
    :param left: volume of left channel 0-100
    :param right: volume of right channel 0-100
    :return: duration in ms
    """
    left_gain = _clamp(int(left), 0, 100) / 100.0
    right_gain = _clamp(int(right), 0, 100) / 100.0
    # A pure tone at full scale is very loud and the volume is set by the player: keep a margin.
    amplitude = 0.5 * 32767
    frames = bytearray()
    total_ms = 0
    for hz, length_ms in tones:
        length_ms = _clamp(int(length_ms), 0, MAX_TONE_LENGTH_MS)
        count = SAMPLE_RATE * length_ms // 1000
        total_ms += length_ms
        if hz <= 0:
            frames += struct.pack("<hh", 0, 0) * count
            continue
        hz = _clamp(float(hz), MIN_HZ, MAX_HZ)
        # Short fade in/out to avoid clicks.
        fade = min(count // 2, SAMPLE_RATE // 200)
        for index in range(count):
            envelope = 1.0
            if fade:
                if index < fade:
                    envelope = index / fade
                elif index >= count - fade:
                    envelope = (count - index) / fade
            sample = (
                amplitude * envelope * math.sin(2 * math.pi * hz * index / SAMPLE_RATE)
            )
            frames += struct.pack(
                "<hh", int(sample * left_gain), int(sample * right_gain)
            )
    with wave.open(path, "wb") as wave_file:
        wave_file.setnchannels(2)
        wave_file.setsampwidth(2)
        wave_file.setframerate(SAMPLE_RATE)
        wave_file.writeframes(bytes(frames))
    return total_ms


class SoundPlayer:
    """
    Play tones and sounds with vlc. The volume is given by the owner (volume of the speech of the bnote).
    The vlc module is loaded when the first sound is played.
    """

    # Number of sounds that can play at the same time. More are ignored (flood of tones).
    MAX_PLAYING = 8

    def __init__(self, get_volume):
        """
        :param get_volume: function without parameter that returns the volume 0-100
        """
        self._get_volume = get_volume
        self._lock = threading.Lock()
        self._players = []
        self._folder = None
        self._counter = 0
        self._vlc = None

    def _get_folder(self):
        if self._folder is None:
            self._folder = tempfile.mkdtemp(prefix="nvda_remote_")
        return self._folder

    def play_tones(self, tones, left=50, right=50):
        with self._lock:
            self._cleanup()
            if len(self._players) >= self.MAX_PLAYING:
                return
            try:
                if self._vlc is None:
                    import vlc

                    self._vlc = vlc
                self._counter += 1
                path = os.path.join(self._get_folder(), f"{self._counter % 64}.wav")
                write_tones(path, tones, left, right)
                player = self._vlc.MediaPlayer(path)
                player.audio_set_volume(int(self._get_volume()))
                player.play()
                self._players.append(player)
            except Exception:
                log.exception("nvda remote: cannot play sound")

    def play_beep(self, hz, length_ms, left=50, right=50):
        self.play_tones([(hz, length_ms)], left, right)

    def play_wave_file(self, file_name):
        self.play_tones(sound_for_wave_file(file_name))

    def stop(self):
        with self._lock:
            for player in self._players:
                try:
                    player.stop()
                except Exception:
                    pass
            self._players = []

    def close(self):
        """Stop the sounds and remove the temporary files."""
        self.stop()
        folder, self._folder = self._folder, None
        if folder:
            shutil.rmtree(folder, ignore_errors=True)

    def _cleanup(self):
        """Forget the players that have finished."""
        playing = []
        for player in self._players:
            try:
                ended = player.get_state() in (
                    self._vlc.State.Ended,
                    self._vlc.State.Stopped,
                    self._vlc.State.Error,
                )
            except Exception:
                ended = True
            if not ended:
                playing.append(player)
        self._players = playing
