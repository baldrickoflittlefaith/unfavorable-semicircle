"""Tests whether the 840 lower rows of the BRILL picture were enlarged together with the upper 160.
Written to be read.

    python3 brill_rhythm.py june_22_brill_composite.jpg OUR-RECONSTRUCTION-brill-not-original.png

BACKGROUND. The videos of BRILL show pixels of the top 160 rows only. The copy posted in June 2022
has 1,000 rows. The second file is a forgery made by this project from the public rows. Two lines
of words are written across it, so that nobody takes it for an original; they are left out here.

WHAT IT SHOWS. In the top 160 rows the brightness changes most often at places that return every
4.411 columns, and from top to bottom every 4.419 rows. In the copy the lower rows have the same
rhythm at the same places. In the forgery the places are wrong.

HOW. 1. For each pair of neighboring columns the share of rows is counted in which the brightness
changes by more than 12 of 255 levels, and in the same way for pairs of rows. 2. The running mean
of 31 values is taken away. 3. The rest is multiplied by a wave with the period to be tested and
added up (one term of a Fourier transform). The size of the sum is the strength, about 1 for a
random order, and its angle the position: 360 degrees are one period.

GIVEN. The two periods for the comparison of the positions. The program also tries all periods from
3 to 8 on the lower rows and prints the strongest, which was not given.

CONTROLS. The strongest period that is not the one in question. The forgery.

EXPECTED. Columns: strength 11.2 in the lower rows, 2 degrees from the upper ones; rows: 7.2, 2 or
3 degrees. Forgery: 47 and 71 degrees off.

WHAT IT DOES NOT SHOW. When the lower rows were painted, or by whom. The upper rows are read from
the copy here; that they agree with the videos is shown by brill_picture.py on the page of BRILL.

Needs Python 3, numpy and Pillow.
"""
import os
import sys

import numpy as np
from PIL import Image

PUBLIC = 160                                       # rows that the videos show
PERIODS = {"columns": 4.411, "rows": 4.419}
WORDS = ((234, 270, 220, 780), (734, 770, 220, 780))   # rows and columns with words on the forgery


def brightness(name):
    picture = np.asarray(Image.open(name).convert("RGB")).astype(float)[-1000:]
    return picture @ [0.299, 0.587, 0.114]


def changes(bright, free, way, first, last):
    """The share of large changes at each place, in the rows from first to last. Only places that are
    free of words are counted."""
    if way == "columns":
        large = (np.abs(np.diff(bright, axis=1)) > 12)[first:last]
        counted = free[first:last, 1:]
        return (large & counted).sum(axis=0) / counted.sum(axis=0)
    large, counted = (np.abs(np.diff(bright, axis=0)) > 12), free[1:]
    return ((large & counted).sum(axis=1) / counted.sum(axis=1))[first:last]


def rhythm(shares, period, begin):
    """Strength and position (degrees) of a period. `begin` is the number of the first place."""
    smooth = np.convolve(np.pad(shares, 15, "reflect"), np.ones(31) / 31, "valid")
    rest = shares - smooth
    places = begin + np.arange(len(rest))
    total = (rest / rest.std() * np.exp(-2j * np.pi * places / period)).sum() / len(rest) ** 0.5
    return abs(total), np.degrees(np.angle(total)) % 360


def main(copy_name, forgery_name):
    for title, name in (("copy of 2022", copy_name), ("forgery", forgery_name)):
        bright = brightness(name)
        free = np.ones(bright.shape, bool)
        for top, bottom, left, right in WORDS if title == "forgery" else ():
            free[top:bottom, left:right] = False
        print(title)
        for way, period in PERIODS.items():
            upper = rhythm(changes(bright, free, way, 0, PUBLIC), period, 0)
            begin = PUBLIC if way == "rows" else 0
            shares = changes(bright, free, way, PUBLIC, 1000)
            lower = rhythm(shares, period, begin)
            apart = abs((upper[1] - lower[1] + 180) % 360 - 180)
            print(f"   {way:7} period {period}: strength above {upper[0]:.1f}, below {lower[0]:.1f}; "
                  f"positions {apart:.0f} degrees apart")
            if title == "copy of 2022":
                tried = np.arange(3, 8, 0.001)
                strength = np.array([rhythm(shares, each, begin)[0] for each in tried])
                others = strength[np.abs(tried - period) > 0.05]
                print(f"           strongest of all periods from 3 to 8 below: "
                      f"{tried[strength.argmax()]:.3f}. CONTROL, the strongest farther than 0.05 "
                      f"away: {others.max():.1f}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    for file_name in sys.argv[1:]:
        if not os.path.isfile(file_name):
            sys.exit(f"There is no file {file_name!r} in this folder.")
    main(*sys.argv[1:])
