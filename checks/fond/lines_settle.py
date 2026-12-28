"""Shows that the colors of the upright lines in FOND settle from top to bottom, as if every row had
been calculated from the row above it. Written to be read.

    python3 lines_settle.py FOND-picture.png

The picture, 200 x 228 pixels, is written by picture_size.py from the eight videos.

WHAT IS MEASURED. In many lines a pixel has two of the three numbers red, green and blue. Their
mixture is given as an angle: 0 degrees if there is only the first, 90 if there is only the second.
The brightness, which changes from pixel to pixel, does not matter to it. The resting value of a column is
the median of its rows 101 to 228.

HOW. 1. The distance from the resting value is measured for red and green, row by row. 2. The rule: a
pixel keeps the same share of this distance that the pixel above it has. The share is fitted on red
and green in columns 1 to 100 only. 3. The rule is applied to pixels that were not used: columns 101
to 200, and the two other pairs of colors. Only pixels are counted whose neighbor above is 3 to 30
degrees from rest, because elsewhere there is nothing to predict.

GIVEN. A number counts as present from 12 of 255 on, and as absent below 8. Columns with fewer than 30 such
pixels in rows 101 to 228, or whose middle half is wider than 4 degrees, are left out.

CONTROLS. The error if the color above simply stayed. The error of the same kind of rule, fitted and
applied from bottom to top: in a finished picture of lines with noise no direction would be better.

EXPECTED. Median distances of about 17 degrees in the first five rows and 0.5 in rows 36 to 40. The
pixel keeps 0.75. On the unused pixels the rule errs by 0.7 to 1.8 degrees, an unchanged color by
2.3 to 3.5, and the rule from bottom to top by 3.2 to 4.7.

LIMIT. A filter that smears a finished picture downward would do the same. Needs Python 3, numpy and
Pillow.
"""
import os
import sys

import numpy as np
from PIL import Image

PRESENT, ABSENT = 12, 8
PAIRS = {"red and green": (0, 1, 2), "green and blue": (1, 2, 0), "red and blue": (0, 2, 1)}


def distances(picture, pair):
    """How far each pixel is from the resting mixture of its column, in degrees; empty (NaN) where
    the pixel does not hold just these two colors or the column does not rest."""
    first, second, absent = (picture[..., number].astype(float) for number in pair)
    angle = np.degrees(np.arctan2(second, first))
    angle[(first < PRESENT) | (second < PRESENT) | (absent >= ABSENT)] = np.nan
    for column in angle.T:
        rest = column[100:][~np.isnan(column[100:])]
        if len(rest) < 30 or np.subtract(*np.percentile(rest, (75, 25))) > 4:
            column[:] = np.nan
        else:
            column -= np.median(rest)
    return angle


def neighbors(away, downwards=True):
    """Each pixel that can be predicted, with the pixel from which it is predicted."""
    known, wanted = (away[:-1], away[1:]) if downwards else (away[1:], away[:-1])
    used = ~np.isnan(known) & ~np.isnan(wanted) & (np.abs(known) >= 3) & (np.abs(known) <= 30)
    return known[used], wanted[used]


def fit(known, wanted):
    """The share with the least squares of the errors, as on the wiki's page of FOND. The share with
    the least median error is lower, 0.65, and predicts about as well."""
    return (known @ wanted) / (known @ known)


def main(name):
    picture = np.asarray(Image.open(name).convert("RGB"))
    if picture.shape[:2] != (228, 200):
        sys.exit("The picture should have 200 x 228 pixels.")
    away = {pair: distances(picture, numbers) for pair, numbers in PAIRS.items()}
    first = away["red and green"]
    print("1. median distance of red and green from rest, in degrees")
    for top in (1, 6, 11, 16, 21, 36, 101, 201):
        rows = np.abs(first[top - 1:top + 4])
        print(f"   rows {top:3} to {top + 4:3}: {np.nanmedian(rows):5.1f}")
    down = fit(*neighbors(first[:, :100]))
    up = fit(*neighbors(first[:, :100], downwards=False))
    print(f"2. a pixel keeps {down:.2f} of the distance of the one above it (from bottom to top: "
          f"{up:.2f})")
    print("3. median error on pixels not used     pixels   rule   CONTROL: unchanged   from below")
    for title, part in (("red and green, columns 101 to 200", first[:, 100:]),
                        ("green and blue, all columns", away["green and blue"]),
                        ("red and blue, all columns", away["red and blue"])):
        known, wanted = neighbors(part)
        below, above = neighbors(part, downwards=False)
        print(f"   {title:36}{len(known):5}{np.median(np.abs(wanted - down * known)):8.1f}"
              f"{np.median(np.abs(wanted - known)):15.1f}"
              f"{np.median(np.abs(above - up * below)):17.1f}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    main(sys.argv[1])
