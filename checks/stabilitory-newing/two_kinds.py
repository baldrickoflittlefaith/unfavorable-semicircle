"""Shows that the hidden picture of ⊕BROTHER consists of two kinds of dots, and where each kind
stands. Written to be read.

    python3 two_kinds.py FOLDER          the folder holds the 56 videos of ⊕BROTHER

THE IDEA. bars.py shows that 37 hidden numbers stand behind the 50 bars of a frame, and that three
of them carry a picture. Number 3 is shown by bar 3 itself. Number 19 is never shown alone, but it
is at least as high as each of the bars 19 to 36, which show the smallest of a run that holds it.
Where all these bars are zero, it is taken as zero here. By assumption, number 3 is called red and
number 19 blue.

THE TEST. The picture has 100 x 100 pixels. Two facts are taken from each: is the red below 60% of
full, and is the blue zero? In squares of 10 x 10 pixels the program measures how the two go
together: +1 always, -1 never. Squares in which fewer than 15% or more than 85% of the pixels have
one of the two marks are left out.

CONTROL. The blue is moved against the red by 13, 26 ... rows and columns, 63 ways in all.

EXPECTED. 35 squares above +0.8 and 7 below -0.8, which stand together at the upper right and form
the wedge. CONTROL: 0.51 at most, up or down.

LIMIT. The names of the colors are assumed. What the wedge means is unknown.

Needs Python 3, numpy, Pillow, ffmpeg, and bars.py in the same folder.
"""
import os
import sys

import numpy as np

from bars import SERIES, drop_empty_end, find_videos, read_bars, runs

SQUARE = 10
CLEAR = 0.8


def together(one, other):
    """The likeness of the two facts in each square, and nothing where it can't be told."""
    count = len(one) // SQUARE
    table = np.full((count, count), np.nan)
    for down in range(count):
        for across in range(count):
            here = np.s_[down * SQUARE:(down + 1) * SQUARE, across * SQUARE:(across + 1) * SQUARE]
            a, b = one[here].ravel(), other[here].ravel()
            if 0.15 < a.mean() < 0.85 and 0.15 < b.mean() < 0.85:
                table[down, across] = np.corrcoef(a, b)[0, 1]
    return table


def main(folder):
    step, side, _ = SERIES["BROTHER"]
    videos = find_videos("BROTHER", folder)
    if len(videos) != 56:
        sys.exit(f"There are {len(videos)} videos of BROTHER in {folder!r}, and not 56.")
    bars = drop_empty_end(np.concatenate([read_bars(video, step) for video in videos]))
    if len(bars) != side * side:
        sys.exit(f"{len(bars):,} sets of bars were read, and not {side * side:,}.")
    red = bars[:, 2].reshape(side, side)
    showing = [bar for bar, run in enumerate(runs(), 1) if 19 in run]
    print(f"number 19 can show in the bars {showing[0] + 1} to {showing[-1] + 1}")
    no_blue = (bars[:, showing].max(axis=1) == 0).reshape(side, side)
    half_red = red < 0.6 * red.max()
    print(f"red below 60%: {half_red.mean():.0%} of the pixels; blue zero: {no_blue.mean():.0%}")

    table = together(half_red, no_blue)
    print("\nsquares of 10 x 10 pixels, from the top. A dot: too few pixels of one sort")
    for row in table:
        print("   " + " ".join("  .  " if np.isnan(value) else f"{value:+.2f}" for value in row))
    print(f"above +{CLEAR}: {(table > CLEAR).sum()} squares; below -{CLEAR}: "
          f"{(table < -CLEAR).sum()} squares")
    strongest = [np.nanmax(np.abs(together(half_red, np.roll(no_blue, (down, right), (0, 1)))))
                 for down in range(0, side, 13) for right in range(0, side, 13) if down or right]
    print(f"CONTROL, blue moved {len(strongest)} ways: {max(strongest):.2f} at most, up or down")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isdir(sys.argv[1]):
        sys.exit(f"There is no folder {sys.argv[1]!r} here.")
    main(sys.argv[1])
