"""Shows that one filter lies over the sound of all videos of BROTHER of Stabilitory Newing, and
that RATE holds the recording of BROTHER 16 without it. Written to be read.

    python3 one_filter.py FOLDER RATE.webm        FOLDER holds the 56 videos

A filter makes some pitches weaker, at the same place whatever is played. The notes in these
sounds differ, so a gap that all have at the same pitch does not come from the notes.

HOW. 1. For each video the average loudness is measured at 49 pitches from 200 to 3,200 Hz, a half
tone apart. 2. Between 380 and 530 Hz, and between 1,070 and 1,300 Hz, the weakest pitch is looked
for, and how far it lies below the pitches around: for the first gap those from 320 to 380 and
from 530 to 600 Hz, for the second those from 1,300 to 1,500 Hz. 3. RATE is BROTHER 16's sound,
played 1.132 times slower. Its pitches are therefore multiplied by 1.132, and the difference is
taken: what is left is the filter alone.

GIVEN. The two ranges, and the factor 1.132.

CONTROL. RATE, measured in the same way as the others.

EXPECTED. All 56 are weakest at 449 Hz, by 18 to 22 decibels, and at 1,199 Hz, by 4 to 11. RATE has
no such gap: 1 decibel in both ranges. BROTHER 16 less RATE leaves 19 decibels at 449 Hz and 9 at
1,199. The pitches are measured in half tones, so the true ones may lie 3% beside.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import os
import re
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 16000
SIZE = 8192
SLOWER = 1.132
PITCHES = 200 * 2 ** (np.arange(49) / 12)


def loudness(video, faster=1.0):
    """The loudness at each pitch, in decibels."""
    wave = sound(video, RATE, 0)
    window, power = np.hanning(SIZE), 0
    for start in range(0, len(wave) - SIZE + 1, SIZE):
        power = power + np.abs(np.fft.rfft(wave[start:start + SIZE] * window)) ** 2
    hertz = np.fft.rfftfreq(SIZE, 1 / RATE) * faster
    half = 2 ** (1 / 24)
    return 10 * np.log10([power[(hertz >= pitch / half) & (hertz < pitch * half)].mean()
                          for pitch in PITCHES])


def between(low, high):
    return (PITCHES >= low) & (PITCHES <= high)


def gaps(curve):
    """For both gaps the weakest pitch and how many decibels it lies below its surroundings."""
    found = []
    for inside, around in ((between(380, 530), between(320, 380) | between(530, 600)),
                           (between(1070, 1300), between(1300, 1500))):
        lowest = curve[inside].min()
        found += [PITCHES[inside][curve[inside].argmin()], curve[around].mean() - lowest]
    return found


def main(folder, rate):
    names = [name for name in os.listdir(folder) if re.search(r"BROTHER \d+[-.]", name)]
    names.sort(key=lambda name: int(re.search(r"BROTHER (\d+)", name)[1]))
    if not names:
        sys.exit(f"The folder {folder!r} holds no videos of BROTHER.")
    table = []
    for name in names:
        curve = loudness(os.path.join(folder, name))
        table.append(gaps(curve))
        if re.search(r"BROTHER 16[-.]", name):
            sixteen = curve
    table = np.array(table)
    print(f"{len(names)} videos of BROTHER")
    for words, k in (("first gap ", 0), ("second gap", 2)):
        pitches, count = np.unique(np.round(table[:, k]), return_counts=True)
        print(f"   {words}: weakest at "
              + ", ".join(f"{pitch:.0f} Hz ({number})" for pitch, number in zip(pitches, count))
              + f"; {table[:, k + 1].min():.0f} to {table[:, k + 1].max():.0f} dB deep")
    plain = loudness(rate)
    first, depth, second, other = gaps(plain)
    print(f"CONTROL, RATE itself: {depth:.0f} dB at {first:.0f} Hz, {other:.0f} dB at "
          f"{second:.0f} Hz")
    first, depth, second, other = gaps(sixteen - loudness(rate, SLOWER))
    print(f"BROTHER 16 less RATE at the same pitches: {depth:.0f} dB at {first:.0f} Hz, "
          f"{other:.0f} dB at {second:.0f} Hz")


if __name__ == "__main__":
    check_files(sys.argv[2:3], __doc__)
    main(sys.argv[1], sys.argv[2])
