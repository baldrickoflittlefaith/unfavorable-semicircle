"""Tests whether the upper rows of the bar at the left of RAPID are the raw numbers of a small
color picture. Written to be read.

    python3 picture_size.py RAPID "RAPID-kvNPLt9dp_8.webm"     writes RAPID-picture.png first
    python3 bar_rows.py RAPID-picture.png

THE IDEA. An uncompressed color picture is stored as one long row of numbers: red, green and blue
of the first pixel, then of the second, and so on, line after line. If such numbers are shown as
grays, two things follow.
  1. A number is most like the one THREE places later, the same color of the next pixel, and less
     like its direct neighbors, which are other colors.
  2. A line of a picture resembles the line above it. If the bar shows pieces of the row of numbers
     cut at equal distances, each of its rows must fit the row before after a move sideways, and
     the move is always the same.

THE TESTS. Rows 0 to 22 of the picture, columns 1 to 76.
  1. The mean difference between a number and the one 1 to 12 places later in the same row.
     CONTROL: rows 100 to 122.
  2. The mean difference between each row and the one before, for all moves from -64 to 64 places.
     CONTROLS: the 23 rows in 1,000 random orders, with all moves allowed; both halves of the rows
     apart; and the rows below, 23 to 45.

EXPECTED. 1: places 3, 6, 9 and 12 stand out, with 9.2 at place 3 against 12.1 at place 1; in the
control the difference only grows with the distance. 2: move 55 is best, at 19.0, also in both
halves; no random order does as well (21.2 at best). In the rows below 55 is number 12.

LIMIT. mnat published this reading first. Which pixels stand where, and the width of the source
picture, do not follow without an assumption about the numbers that are not shown. In test 1 the
moves of 1 and 2 are low as well, as in a picture with little color.

Needs Python 3, numpy and Pillow.
"""
import os
import sys

import numpy as np
from PIL import Image

COLUMNS = slice(1, 77)
UPPER, LOWER, ELSEWHERE = (0, 23), (23, 46), (100, 123)
MOVES = range(-64, 65)


def inside_a_row(rows):
    return {step: np.abs(rows[:, step:] - rows[:, :-step]).mean() for step in range(1, 13)}


def between_rows(rows):
    """For each move the mean difference of a row and the moved row before it."""
    width, found = rows.shape[1], {}
    for move in MOVES:
        here, before = rows[1:], rows[:-1]
        if move >= 0:
            here, before = here[:, :width - move], before[:, move:]
        else:
            here, before = here[:, -move:], before[:, :width + move]
        found[move] = np.abs(here - before).mean()
    return found


def main(name):
    picture = np.asarray(Image.open(name).convert("RGB")).astype(float)
    if picture.shape != (500, 500, 3):
        sys.exit("The picture must have 500 x 500 pixels. picture_size.py writes it.")
    grey = picture[:, COLUMNS, 0]

    print("1. INSIDE A ROW: mean difference, of 255 levels, from the number so many places later")
    print("                     " + "".join(f"{step:6d}" for step in range(1, 13)))
    for title, part in (("rows 0 to 22", UPPER), ("CONTROL, 100 to 122", ELSEWHERE)):
        found = inside_a_row(grey[slice(*part)])
        print(f"   {title:18s}" + "".join(f"{value:6.1f}" for value in found.values()))

    print("\n2. BETWEEN ROWS: the best moves, with the mean difference")
    for title, (first, end) in (("rows 0 to 22", UPPER), ("rows 0 to 11", (0, 12)),
                                ("rows 11 to 22", (11, 23)), ("CONTROL, 23 to 45", LOWER)):
        found = between_rows(grey[first:end])
        best = sorted(found, key=found.get)
        print(f"   {title:18s} " + ", ".join(f"{move} ({found[move]:.1f})" for move in best[:4])
              + f"; middle of all {np.median(list(found.values())):.1f}; 55 is number "
              f"{best.index(55) + 1}")
    rows, chance = grey[slice(*UPPER)], np.random.default_rng(1)
    real = min(between_rows(rows).values())
    lowest = [min(between_rows(rows[chance.permutation(len(rows))]).values())
              for _ in range(1000)]
    print(f"   CONTROL, rows 0 to 22 in 1,000 random orders: {min(lowest):.1f} at best; "
          f"{sum(value <= real for value in lowest)} do as well")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r} here. picture_size.py writes it.")
    main(sys.argv[1])
