"""Shows that DEPTH and HARVEST are not copies of each other's public version. Written to be read.

    python3 one_source.py HARVEST-picture.png DEPTH_composite.png

BACKGROUND. The clips of DEPTH, posted on Twitter in 2016, give a picture that also stands in the
first 172 rows of the YouTube video HARVEST; depth_in_harvest.py shows this. DEPTH 0 to 28512 were
posted from June 17 to July 14, 2016, HARVEST on October 10, the other clips of DEPTH in November.

THE QUESTION. Could one have been made from the public version of the other?

DEPTH FROM HARVEST? The clips of June and July are older than HARVEST. The clips of November could
have been copied from it. They would then agree with it more closely than those of June and July,
because a copy of a copy differs from its source by the errors of one step only.

HARVEST FROM DEPTH? Of DEPTH, 254 clips are missing, four pixels each. HARVEST has colors there. If
they had been filled in without knowledge, they would fit their surroundings worse than the colors
of clips that were posted. And HARVEST goes on for 528 rows below the part that DEPTH shows.

THE FILES. HARVEST-picture.png is written by picture_size.py from the video. DEPTH_composite.png is
tomasfra's picture, tomasf.se/projects/semi/DEPTH_composite.png.

GIVEN. The dates. That clips up to 28153 are of June and July and those from 28513 of November; the
numbers between were posted both times (depth_again.py) and are left out of the first test.

CONTROLS. For the missing clips, as many posted clips picked at random, 300 times, and colors
taken from random places of the picture.

EXPECTED. The November clips are hardly closer to HARVEST than the others. At the missing clips
HARVEST fits as well as elsewhere, at 59%, and random colors fit at 32%.
It is not excluded that somebody saved the clips and painted in the missing places with care.

Needs Python 3, numpy and Pillow.
"""
import os
import sys

import numpy as np
from PIL import Image

WIDTH, ROWS, CLIPS = 700, 172, 30001
NEAR = 12                                                 # levels of 255


def fits(picture, pixels, colours=None):
    """The share of the pixels that are within NEAR levels of a pixel above, below or beside them,
    counted only where these four are not all the same."""
    row, column = pixels // WIDTH, pixels % WIDTH
    inside = (row > 0) & (row < ROWS - 1) & (column > 3) & (column < WIDTH - 4)
    row, column = row[inside], column[inside]
    own = picture[row, column] if colours is None else colours[inside]
    # Beside a pixel the next clip begins up to four pixels away
    first = column // 4 * 4
    around = np.stack([picture[row - 1, column], picture[row + 1, column],
                       picture[row, first - 1], picture[row, first + 4]])
    differ = np.ptp(around, axis=0).max(axis=1) > 2 * NEAR
    close = (np.abs(around - own).max(axis=2) <= NEAR).any(axis=0)
    return close[differ].mean(), differ.sum()


def main(harvest, depth):
    whole = np.asarray(Image.open(harvest).convert("RGB")).astype(int)
    clips = np.asarray(Image.open(depth).convert("RGBA")).astype(int)
    if whole.shape != (WIDTH, WIDTH, 3) or clips.shape != (ROWS, WIDTH, 4):
        sys.exit("The pictures must have 700 x 700 and 700 x 172 pixels.")
    upper = whole[:ROWS]
    number = np.arange(ROWS * WIDTH) // 4
    there = (clips[:, :, 3] > 0).ravel()
    away = np.abs(upper - clips[:, :, :3]).max(axis=2).ravel()
    lit = there & (upper.max(axis=2).ravel() > 40)
    print("DEPTH from HARVEST? Share of the pixels that are not black, by the difference")
    kind = (upper // 64 @ (16, 4, 1)).ravel()             # 64 kinds of colour
    june, november = lit & (number <= 28153), lit & (number > 28512)
    kinds = [k for k in range(64) if min((kind[june] == k).sum(), (kind[november] == k).sum()) > 20]
    weight = np.array([(kind[november] == k).sum() for k in kinds])
    for limit in (1, 3):
        parts = [np.average([(away[part & (kind == k)] <= limit).mean() for k in kinds],
                            weights=weight) for part in (june, november)]
        print(f"   within {limit}: June {parts[0]:.0%}, November {parts[1]:.0%} "
              f"(the same {len(kinds)} kinds of color, {june.sum():,} and {november.sum():,} "
              "pixels)")

    print("HARVEST from DEPTH?")
    missing = np.flatnonzero(~there & (number < CLIPS))
    print(f"   missing clips: {len(missing) // 4}; HARVEST's rows below: {WIDTH - ROWS}")
    share, count = fits(upper, missing)
    print(f"   HARVEST fits its surroundings at {share:.0%} of {count} missing pixels with "
          "uneven surroundings")
    random = np.random.default_rng(1)
    posted = np.flatnonzero(there.reshape(-1, 4).all(axis=1)[:CLIPS])
    others = [fits(upper, (random.choice(posted, len(missing) // 4, False)[:, None] * 4
                           + np.arange(4)).ravel())[0] for _ in range(300)]
    print(f"   CONTROL, posted clips: {np.median(others):.0%} in the middle, "
          f"{np.percentile(others, 5):.0%} to {np.percentile(others, 95):.0%} in nine of ten")
    painted = [fits(upper, missing, upper.reshape(-1, 3)[random.integers(0, ROWS * WIDTH,
                                                                          len(missing))])[0]
               for _ in range(300)]
    print(f"   CONTROL, colors from random places: {np.median(painted):.0%}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or not all(os.path.isfile(name) for name in sys.argv[1:]):
        sys.exit(__doc__)
    main(*sys.argv[1:])
