"""Shows that the noise of 809259 begins with a list that repeats one word about 2,100 times, and
that the word is FindInBlueprintManager, a name of the Unreal Engine. Written to be read.

    python3 engine_name.py "♐809259-dUPdCbG1qS4.mp4"

WHY THIS NAME. The engine's editor keeps a list for finding words in a Blueprint, a program drawn
as boxes and lines, and writes this name into the list again and again.

HOW. The file was opened as sound with one byte for each height, left and right in turn. The list
stores two bytes for each letter, the second of which is 0. So all letters stand on one side, one
letter for each height: "F" is byte 70, "i" 105, and so on.
1. WITHOUT THE NAME. The stretch of 36 heights that returns most often on the right side is looked
for, and all its copies are averaged, which removes most of the blur of the compression.
2. WITH THE NAME. The 22 letters are laid on the average, at every place, and the program measures
how far the two are apart, in steps of 255.

GIVEN. The name, for step 2, and the part of the sound: from 1.2 to 7.8 seconds.

CONTROLS. 5,000 other orders of the same letters, and the name backward.

EXPECTED. The stretch returns 2,097 times, from 1.29 to 7.61 seconds. The name lies 2.1 steps
from the average, the best other order of its letters 6.0, and the name backward 10.6.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

NAME = "FindInBlueprintManager"
RATE = 44100
START, SECONDS = 1.2, 6.6
WIDE = 36                                          # heights in the stretch that is looked for
SAME = 0.94
TREBLE = 15800                                     # hertz: the video keeps nothing above this


def commonest(wave):
    """The places of the stretch that returns most often, found from 400 stretches that are spread
    over the sound."""
    rows = np.lib.stride_tricks.sliding_window_view(wave.astype(np.float32), WIDE)
    rows = rows - rows.mean(axis=1, keepdims=True)
    rows /= np.maximum(np.linalg.norm(rows, axis=1, keepdims=True), 0.05)
    best = np.zeros(0, int)
    for start in np.linspace(0, len(rows) - 1, 400).astype(int):
        places = np.flatnonzero(rows @ rows[start] > SAME)
        if len(places) > len(best):
            best = places
    return best[np.r_[True, np.diff(best) > 5]] if len(best) else best


def as_heard(letters):
    """The letters between zeros, without the highest pitches, as in the video."""
    row = np.zeros(256)
    row[100:100 + len(letters)] = letters
    spectrum = np.fft.rfft(row)
    spectrum[np.fft.rfftfreq(256, 1 / RATE) > TREBLE] = 0
    return np.fft.irfft(spectrum, 256)[100:100 + len(letters)]


def apart(letters, average):
    """How far the letters are from the average at their best place."""
    row = as_heard(letters)
    return min(np.abs(average[k:k + len(row)] - row).mean()
               for k in range(len(average) - len(row) + 1))


def main(video):
    right = sound(video, RATE, 1, START, SECONDS)
    places = commonest(right)
    print(f"1. The commonest stretch of {WIDE} heights on the right side returns {len(places):,} "
          f"times, from {START + places[0] / RATE:.2f} to {START + places[-1] / RATE:.2f} s")
    # 20 more heights on either side, because the stretch may begin in the middle of the word
    inner = places[(places >= 20) & (places + WIDE + 20 <= len(right))]
    average = np.mean([right[place - 20:place + WIDE + 20] for place in inner], axis=0) * 128 + 128
    print("   the average as bytes:", " ".join(f"{value:.0f}" for value in average))
    letters = np.frombuffer(NAME.encode(), np.uint8).astype(float)
    print(f"2. {NAME} is {apart(letters, average):.1f} steps of 255 from the average")
    chance = np.random.default_rng(1)
    others = [apart(chance.permutation(letters), average) for _ in range(5000)]
    print(f"   CONTROL, 5,000 other orders of its letters: {min(others):.1f} at best, "
          f"{np.median(others):.1f} in the middle case; backward {apart(letters[::-1], average):.1f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
