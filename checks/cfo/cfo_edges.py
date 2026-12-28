"""Tests whether copies of the CFO picture join at their edges. Written to be read.

    python3 cfo_edges.py CFO-picture.png

The picture is written by picture_size.py, which this wiki also gives, from the video CFO.

WHAT IT SHOWS. The right edge of the picture continues at the left edge of a copy beside it. For
the bottom and the top this is not shown.

HOW. The last column is compared with the first, and the last row with the first. The likeness
(correlation) is 1 for the same colors and 0 for unrelated ones.

CONTROLS. How alike neighboring lines inside the picture are, which a perfect join would reach. How
often two lines more than 60 pixels apart, counted across the edge as well, are at least as alike
as the two edges: this is luck.

EXPECTED. Right against left 0.185, inside 0.236, reached by 1% of the unrelated pairs. Bottom
against top 0.086, inside 0.220, reached by 20 or 21%.

WHAT IT DOES NOT SHOW. That the bottom and the top do not join: a weak join would give the same
result.

Needs Python 3, numpy and Pillow.
"""
import os
import sys

import numpy as np
from PIL import Image

FAR = 60


def main(name):
    picture = np.asarray(Image.open(name).convert("RGB")).astype(float)
    print(f"{picture.shape[1]} x {picture.shape[0]} pixels")
    for title, lines in (("right against left", picture.transpose(1, 0, 2)),
                         ("bottom against top", picture)):
        count = len(lines)
        alike = np.corrcoef(lines.reshape(count, -1))           # every line with every other
        edges = alike[-1, 0]
        inside = np.median(np.diagonal(alike, 1))
        one, other = np.triu_indices(count, 1)
        apart = np.minimum(other - one, count - (other - one))
        unrelated = alike[one, other][apart > FAR]
        print(f"{title}: likeness {edges:.3f}. CONTROLS: neighboring lines inside {inside:.3f}; "
              f"{(unrelated >= edges).mean():.0%} of {len(unrelated):,} unrelated pairs are as alike")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r} in this folder. picture_size.py writes it.")
    main(sys.argv[1])
