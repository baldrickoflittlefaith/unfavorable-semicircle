"""Tells a repeated frame from a color that was sent twice. Written to be read.

    python3 repeated_frames.py VIDEO [VIDEO ...]

BACKGROUND. In many long videos the color stays the same once in every six frames. This has two
possible causes. If a film of 25 pictures a second is saved with 30, one finished picture in six is
shown twice. Or the maker sent the same color in two pictures, for example the first corner of a
square again as its last.

WHAT IT SHOWS. The frames carry a few stray dots at random places. A finished picture that is shown
twice has its dots at the same places both times. Two pictures of the same color have new dots.

HOW. 1. The first 6,000 frames are read at 50 x 50 points. The color of a frame is its middle
color. 2. Frames are counted from 0. For each of the six places in a group of six, the program
calculates how much the color differs from the frame before, on average. 3. For the same pairs it
compares the dots: the number that stand in both frames at the same point, divided by the number
that stand in either. This is 1 if all dots are the same, and 0 if none is. Pairs without dots are
left out.

GIVEN. The groups of six, and that a dot differs from the middle by more than 25 of 255 levels.

CONTROL. The other five places of the same video. There the picture is new in both cases, so the
dots must differ.

EXPECTED. PORT, RUN, CFO, COEF, FMI and REVI, on the disputed accounts: at one place of the six the
color hardly changes, and nearly all dots stay. LOCUS, MOTH, STEM and CULLET, on the accepted
accounts: at one place the color changes least, but the dots are new there as everywhere. NODE and
GEN have only smudges of the compression in place of dots, so few pairs can be compared. AZO has
no dots.

Needs Python 3, numpy and ffmpeg, and stray_dots.py and video_steps.py in the same folder.
"""
import os
import sys

import numpy as np

from stray_dots import find_dots
from video_steps import check_files, pictures

FRAMES = 6000


def main(videos):
    print("            place in the six frames:  0      1      2      3      4      5")
    for video in videos:
        colors, dots = [], []
        for frame in pictures(video, 50, count=FRAMES):
            colors.append(np.median(frame.reshape(-1, 3), axis=0))
            light, dark = find_dots(frame.mean(axis=2))
            dots.append(light | dark)
        change = np.abs(np.diff(colors, axis=0)).mean(axis=1)
        both = np.array([(a & b).sum() for a, b in zip(dots, dots[1:])])
        either = np.array([(a | b).sum() for a, b in zip(dots, dots[1:])])
        place = np.arange(1, len(dots)) % 6
        print(f"{os.path.basename(video)}, {len(dots):,} frames")
        changes = [change[place == k].mean() for k in range(6)]
        print("   change of the color, in levels " + "".join(f"{value:7.1f}" for value in changes))
        if not either.any():
            print("   no dots: this video cannot be tested")
            continue
        shares, pairs = [], []
        for k in range(6):
            here = (place == k) & (either > 0)
            pairs.append(here.sum())
            shares.append((both[here] / either[here]).mean() if here.any() else np.nan)
        print("   share of the dots that stay    " + "".join(f"{value:7.2f}" for value in shares))
        still = int(np.argmin(changes))
        print(f"   the color changes least at place {still}: {shares[still]:.2f} of the dots stay, "
              f"in {pairs[still]:,} pairs.  CONTROL, the other places: at most "
              f"{max(share for k, share in enumerate(shares) if k != still):.2f}", flush=True)


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1:])
