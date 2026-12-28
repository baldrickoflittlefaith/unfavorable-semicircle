"""Shows which pieces of DEPTH stand at the edges of the recording in BRINE and 574016, where only a
part of them is heard. Written to be read.

    python3 brine_parts.py JOINED.mp4 DEPTH_composite.png 574016.mp4 BRINE [BRINE ...]

JOINED.mp4 is https://youtu.be/EZjXKBDxSE0, and BRINE stands for copies of BRINE 8 and BRINE 3.
brine_under_hiss.py finds the pieces that BRINE plays whole, and depth_files.py those in 574016.

HOW. The pieces of DEPTH are numbered as files 0 to 100 without these videos. They are cuts of 2.3
seconds from one recording. BRINE 8 plays files 31 to 33 whole, BRINE 3 plays file 90, and 574016 files
0 to 8. If the numbers follow the recording, the short rest of sound before file 31 must be the end of
file 30, that before 90 the end of file 89, and that after 8 the beginning of file 9. The program finds
the whole piece, goes 2.3 seconds back or on from there, and lays the end (or the beginning) of ALL 100
pieces on this place, give or take 0.12 seconds. The right one should fit best.

GIVEN. The length of the rest: 0.3 seconds, and 0.24 in 574016.
CONTROL. The 99 other pieces at the same place. The rest is short and the recording has a hum, so
that they reach high values too; the order of the likenesses decides.

EXPECTED. 574016: file 9 is the best of 100, with 0.99 (the next 0.69). BRINE 8: file 30, with 0.86
(0.74), and 0.90 (0.79) in the MP4 copy of the 2023 archive, which is cleaner. BRINE 3: file 89,
with 0.70 (0.45), and 0.81 (0.69) in the MP4 copy.
NOT SHOWN. File 51 before 52 in BRINE 2: there little but the hum is heard, and other pieces fit as
well.
Needs Python 3, numpy, Pillow and ffmpeg, and video_steps.py, depth_files.py and brine_under_hiss.py in
the same folder.
"""
import os
import re
import sys

import numpy as np

import depth_files as depth
from brine_under_hiss import RATE, only_pitches, without_hiss
from video_steps import check_files, sound

APART = 2.3                                       # seconds from one file to the next
# video: the piece found whole, the piece sought, where it lies, the part of it that is compared
SOUGHT = {"BRINE 8": (31, 30, -APART, 1.9, 2.2), "BRINE 3": (90, 89, -APART, 1.9, 2.2),
          "574016": (8, 9, APART, 0.16, 0.40)}


def main(joined, composite, videos):
    starts = depth.clip_starts(depth.picture_starts(joined))
    numbers = depth.numbers_of_clips(composite, len(starts))[::-1]    # the video runs backwards
    row = depth.random_numbers(depth.START, int(max(numbers)) + 2)
    plain, first = depth.load_sound(joined).astype(float), {}
    filtered = only_pitches(plain)
    for number, start in zip(numbers, starts):
        file = int(row[number] / depth.M * depth.FILES)
        if file != depth.SILENT_FILE:
            first.setdefault(file, start / depth.FRAMES)
    for video in videos:
        name = os.path.basename(video)
        known, wanted, away, begin, end = SOUGHT[re.search("|".join(SOUGHT), name)[0]]
        whole, clean = ((plain, sound(video, RATE)) if "574016" in name
                        else (filtered, without_hiss(video)[0]))
        value, place = depth.best_place(
            depth.cut(whole, first[known] + depth.FIRST, depth.LENGTH), clean)
        place -= depth.FIRST
        print(f"{name}: file {known} is found whole at {place:.2f} s, likeness {value:.2f}")
        around = depth.cut(clean, place + away + begin - 0.12, end - begin + 0.24)
        fits = {file: depth.best_place(depth.cut(whole, second + begin, end - begin), around)[0]
                for file, second in first.items()}
        order = sorted(fits, key=fits.get, reverse=True)
        print(f"   {'before' if away < 0 else 'after'} it, file {wanted}: {fits[wanted]:.2f}, place "
              f"{order.index(wanted) + 1} of {len(order)}. CONTROL, the best others: "
              + ", ".join(f"file {f} {fits[f]:.2f}" for f in [f for f in order if f != wanted][:3]))


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, least=3)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
