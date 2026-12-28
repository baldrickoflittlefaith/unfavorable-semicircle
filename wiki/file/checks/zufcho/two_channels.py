"""Shows that the two channels of ZUFCHO hold unrelated sounds, and that the right one says E in
the usual voice. Written to be read.

    python3 two_channels.py ZUFCHO-VVUJIxHRHUU.webm ♐100453-9zdcg1wzGYU.mp4

BACKGROUND. In the video 100453, of the original series of 2015, a man reads A to Z and 0 to 9. The
short clips of the first channel were cut from this reading.

HOW. 1. The left channel is laid on the right one, moved by up to half a second either way, before
the handshake (0 to 2.8 seconds) and during it (2.81 to 3.79). The likeness (correlation) is 1 if
two waves are the same, 0 if they are unrelated. 2. The 36 words are cut out of the reading, and
each is laid on every place of the right channel before the handshake.

GIVEN. The time of the handshake, and the order of the reading.

CONTROLS. 1: the left channel played backward, which has the same pitches. 2: the 35 other
characters, and the E played backward.

EXPECTED. 1: 0.08 and 0.20, about the same as backward (0.08 and 0.18). 2: E at 0.99, and the next
character, N, at 0.82.

WHAT IT DOES NOT SHOW. What the left channel says, or from which copy the E was taken. Someone who
says E twice makes two different waves, so it is this recording.

Needs Python 3, numpy and ffmpeg, and video_steps.py, voice_in_video.py and one_recording.py in the
same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound
from voice_in_video import RATE as VOICE_RATE, Listener, cut_words

RATE = 44100
LOWEST, HIGHEST = 60, 3500                         # pitches compared between the channels
PARTS = (("before the handshake", 0.0, 2.8), ("during the handshake", 2.81, 3.79))


def band(wave):
    pitches = np.fft.rfft(wave)
    hertz = np.fft.rfftfreq(len(wave), 1 / RATE)
    pitches[(hertz < LOWEST) | (hertz > HIGHEST)] = 0
    return np.fft.irfft(pitches, len(wave))


def best_shift(one, other):
    """The highest likeness at any shift up to half a second."""
    size, most = 2 ** 19, RATE // 2
    products = np.fft.irfft(np.fft.rfft(one, size) * np.conj(np.fft.rfft(other, size)), size)
    near = np.r_[products[:most], products[-most:]]
    return np.abs(near).max() / np.sqrt((one @ one) * (other @ other))


def main(video, reading):
    left, right = (band(sound(video, RATE, side)) for side in (0, 1))
    print("1. the left channel against the right one")
    for title, begin, end in PARTS:
        one, other = (wave[int(begin * RATE):int(end * RATE)] for wave in (left, right))
        still = abs(one @ other) / np.sqrt((one @ one) * (other @ other))
        print(f"   {title}: {still:.3f} as they stand, {best_shift(one, other):.2f} at the best "
              f"shift. CONTROL, left backward: {best_shift(one[::-1], other):.2f}")

    words = cut_words(reading)
    stretch = sound(video, VOICE_RATE, 1)[:int(2.8 * VOICE_RATE)]
    listener = Listener(words, len(stretch))
    print("2. the voice in the right channel, compared with the 36 characters")
    print(f"   {listener.best(listener.hear(stretch))}")
    backwards = Listener({"E": words["E"][::-1]}, len(stretch)).hear(stretch)
    print(f"   CONTROL, the E backward: {backwards[0]:.2f}")


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(*sys.argv[1:3])
