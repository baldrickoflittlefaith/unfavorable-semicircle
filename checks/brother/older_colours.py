"""Compares the brightnesses of the two equal squares in BROTHER. Written to be read.

    python3 picture_size.py BROTHER "BROTHER 0 ..." ...    writes BROTHER-picture.png first
    python3 older_colours.py BROTHER-picture.png

THE BACKGROUND. One square of BROTHER, standing on its corner, is in the picture twice: in the
middle, and cut into four quarters at the corners (copied_parts.py shows it). Which of the two is
nearer to the original?

THE IDEA. A picture drawn with few colors holds few different numbers. Any later change of size or
color adds many between them. The square with fewer numbers has been changed less.

THE TEST. A LEVEL is a number that at least 1.5% of the lit values have; lit means above 20 of 255.
The levels are read from every second row of the corner square only. Then the share of lit values
within 2 of a level is counted in the other rows of that square, in the middle square and in the
rest of the picture. CONTROLS: the levels moved by 10, 20 and 30; and levels read in the same way
from the middle square, which could fit that one better.

EXPECTED. 85% of the corner square's lit values lie on its levels, 30% of the middle's and 33% of
the rest. (The wiki gives 83, 28 and 33%, read from all rows.) Moved levels: 3% at most. Levels
read from the middle square hold only 7% of its own values.

WHAT IT MEANS. The corner square holds an older state of the colors: very likely, because a change
that brings values together on eight levels would give the same count. Its dots are not the same as
those of the middle, so it is no exact copy.

Needs Python 3, numpy and Pillow.
"""
import os
import sys

import numpy as np
from PIL import Image

HALF = 146                                 # from the middle of the square to its corner, in pixels
LIT = 20
COMMON = 0.015
NEAR = 2


def share_on(values, levels):
    """The share of the lit values that lie on one of the levels or up to NEAR beside it."""
    lit = values[values > LIT].astype(int)
    return np.isin(lit, [level + step for level in levels
                         for step in range(-NEAR, NEAR + 1)]).mean()


def read_levels(values):
    lit = values[values > LIT]
    return np.flatnonzero(np.bincount(lit, minlength=256) >= COMMON * len(lit)).tolist()


def main(name):
    picture = np.asarray(Image.open(name).convert("RGB"))
    if picture.shape[:2] != (512, 512):
        sys.exit("The picture must have 512 x 512 pixels. picture_size.py writes it.")
    rows, columns = np.mgrid[:512, :512]
    from_middle = abs(rows - 255.5) + abs(columns - 255.5)
    middle = from_middle <= HALF
    corner = np.roll(middle, (256, 256), (0, 1))
    from_corner = np.roll(from_middle, (256, 256), (0, 1))
    rest = (from_middle > 150) & (from_corner > 150)
    # The two squares hold the same shapes, so every second row of each is comparable
    even = rows % 2 == 0
    for title, source in (("corner", corner), ("middle", middle)):
        levels = read_levels(picture[source & even])
        print(f"levels read from every second row of the {title} square: {levels}")
        for place, area in (("corner square", corner & ~even), ("middle square", middle & ~even),
                            ("rest", rest)):
            print(f"   {place:14s} {share_on(picture[area], levels):.0%} of the lit values "
                  "lie on them")
        if title == "corner":
            moved = [share_on(picture[corner & ~even], [level + step for level in levels])
                     for step in (10, 20, 30)]
            print("   CONTROL, levels moved by 10, 20 and 30, corner square: "
                  + ", ".join(f"{share:.0%}" for share in moved))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r} here. picture_size.py writes it.")
    main(sys.argv[1])
