"""Tests whether the dark rows at the bottom of HARVEST are two flat sheets of small squares in 3D.
Written to be read.

    python3 picture_size.py HARVEST "HARVEST-....webm"     writes HARVEST-picture.png first
    python3 dark_bands.py HARVEST-picture.png

THE IDEA. Each color is read as a place in space: red and green are the place on the ground, blue
the height. The 3D program Blender has a tool, Remesh, that lists the squares of a surface box by
box: the ground is divided into four quarters, each quarter into four again, and so on, and the
list always finishes one box before it goes to the next.

THE TESTS. Rows are counted from 1. Rows 630 to 674 are the first sheet, 676 to 699 the second.
  1. BOX BY BOX? Each row has a middle color. The number of its box is calculated from red and
     green. It must never fall from one row to the next. The position and the size of the ground
     are not known, so 11,520 are tried and the best is taken. CONTROLS: the rows in random order,
     500 times, with the same choice; and the boxes counted with green before red.
  2. SQUARES? A square of six pixels gives six nearly equal colors. A jump of red or green can then
     fall on one of the six places only. Each row is expected to begin one pixel further in its
     square than the row before, so the place is (column + row) mod 6. CONTROLS: rows that begin
     at random, 2,000 times; and other rules for the place.
  3. TWO SHEETS? Where a square of the second sheet lies within 3 levels of one of the first in red
     and green, which is higher in blue? Averages for each pair of rows with 30 or more such pairs.

EXPECTED. The number of the box falls 2 times in 67 pairs of rows; in random order 23 times or
more, and with green first 11. The jumps gather at column + 1 x row, 48% at one of six places; rows
that begin at random give 30% at most, the other rules 31%. The second sheet is higher in all 40
pairs of rows that meet, by 2.0 levels in the middle case.

LIMIT. This does not show that Blender's Remesh made the list: another program with the same method
would give this order. The third test uses the beginning of the squares that the second found.
What the sheets show is unknown.

Needs Python 3, numpy and Pillow.
"""
import os
import sys
from collections import defaultdict

import numpy as np
from PIL import Image

FIRST, SECOND = (630, 674), (676, 699)                 # rows, counted from 1
HALVINGS = 5
STARTS = range(-12, 6)                                 # where the ground may begin, in levels
WIDTHS = range(110, 150)                               # and its width
SQUARE = 6                                             # pixels
JUMP = 3                                               # levels
NEAR = 3                                               # levels


def spread_bits(number):
    """The bits of the number with a free place after each one."""
    return sum((number >> bit & 1) << 2 * bit for bit in range(HALVINGS))


BITS = np.array([spread_bits(number) for number in range(2 ** HALVINGS)])


def box_numbers(ground, first, second):
    """For every position of the ground the number of each row's box, in one table."""
    def along(values, start, width):
        place = ((values - start) / width * 2 ** HALVINGS).astype(int)
        return BITS[np.clip(place, 0, 2 ** HALVINGS - 1)]
    return np.array([2 * along(ground[:, first], one, width) + along(ground[:, second], two, width)
                     for width in WIDTHS for one in STARTS for two in STARTS])


def fewest_falls(tables, orders):
    """How often the number falls inside the two sheets, at the best position."""
    return min(sum((np.diff(table[:, order], axis=1) < 0).sum(axis=1)
                   for table, order in zip(tables, orders)))


def test_boxes(sheets):
    middle = [np.median(sheet, axis=1) for sheet in sheets]
    in_order = [np.arange(len(rows)) for rows in middle]
    pairs = sum(len(rows) - 1 for rows in middle)
    print(f"1. BOX BY BOX: how often the number of the box falls, in {pairs} pairs of rows")
    for name, first, second in (("red before green", 0, 1), ("CONTROL, green before red", 1, 0)):
        tables = [box_numbers(rows, first, second) for rows in middle]
        print(f"   {name:26s} {fewest_falls(tables, in_order)}")
        if first == 0:
            chance = np.random.default_rng(1)
            falls = [fewest_falls(tables, [chance.permutation(rows) for rows in in_order])
                     for _ in range(500)]
            print(f"   {'CONTROL, random order':26s} {min(falls)} to {max(falls)}")


def test_squares(rows, numbers):
    found = []
    for row, line in zip(numbers, rows[..., :2]):
        for column in range(4, len(line) - 3):
            # A jump must last: the four pixels before and the four from here on differ as well
            if (np.abs(line[column] - line[column - 1]).max() >= JUMP and np.abs(
                    line[column:column + 4].mean(axis=0)
                    - line[column - 4:column].mean(axis=0)).max() >= JUMP):
                found.append((column, row - FIRST[0]))
    columns, lines = np.array(found).T
    print(f"\n2. SQUARES: {len(columns)} jumps of {JUMP} levels or more, by the six places")
    for times in range(SQUARE):
        count = np.bincount((columns + times * lines) % SQUARE, minlength=SQUARE)
        rule = f"column + {times} x row"
        print(f"   {rule:18s} {' '.join(f'{k:4d}' for k in count)}   the fullest holds "
              f"{count.max() / len(columns):.0%}")
    chance, best = np.random.default_rng(1), []
    for _ in range(2000):
        begin = chance.integers(0, SQUARE, lines.max() + 1)
        best.append(np.bincount((columns + begin[lines]) % SQUARE).max() / len(columns))
    print(f"   CONTROL, rows that begin at random: {max(best):.0%} at most")


def squares_of(rows, numbers):
    """The mean color of each whole square, with its row."""
    found = []
    for row, line in zip(numbers, rows):
        begin = -(row - FIRST[0]) % SQUARE
        line = line[begin:]
        whole = line[:len(line) // SQUARE * SQUARE].reshape(-1, SQUARE, 3).mean(axis=1)
        found += [(row, *colour) for colour in whole]
    return np.array(found)


def test_sheets(sheets, numbers):
    lower, upper = (squares_of(*pair) for pair in zip(sheets, numbers))
    heights = defaultdict(list)
    for row, *colour in upper:
        away = np.hypot(lower[:, 1] - colour[0], lower[:, 2] - colour[1])
        for other in lower[away <= NEAR]:
            heights[other[0], row].append(colour[2] - other[3])
    steps = np.array([np.mean(some) for some in heights.values() if len(some) >= 30])
    print(f"\n3. TWO SHEETS: in {len(steps)} pairs of rows that meet, the second sheet is higher in "
          f"{(steps > 0).sum()}")
    print(f"   by {np.median(steps):.2f} levels of blue in the middle case, "
          f"{steps.min():.2f} to {steps.max():.2f}")


def main(name):
    picture = np.asarray(Image.open(name).convert("RGB")).astype(float)
    if picture.shape != (700, 700, 3):
        sys.exit("The picture must have 700 x 700 pixels. picture_size.py writes it.")
    numbers = [np.arange(first, last + 1) for first, last in (FIRST, SECOND)]
    sheets = [picture[rows - 1] for rows in numbers]
    test_boxes(sheets)
    both = np.arange(FIRST[0], SECOND[1] + 1)
    test_squares(picture[both - 1], both)
    test_sheets(sheets, numbers)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r} here. picture_size.py writes it.")
    main(sys.argv[1])
