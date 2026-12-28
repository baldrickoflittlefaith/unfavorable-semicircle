"""Shows two things in the picture of JALVINSACH: its rows were moved sideways, and a grid that lies
over it was not. Written to be read.

    python3 rows_and_grid.py JALVINSACH-picture.png

The picture, 1,000 x 250 pixels, is written by picture_size.py from the video. It consists of
scattered dots. A dot is a pixel in which red, green or blue exceeds 60 of 255.

1. THE GRID. Every column and every row is sorted by what is left when its number, counted from 1,
is divided by 12. If a grid of 12 pixels lies over the picture, one remainder stands out. In the
columns the share of dots is compared, in the rows the number of dots in which red, green and blue
are nearly equal.

2. THE MOVED ROWS. A bright streak runs down the picture, with a dark band on each side. In every
row its left and its right border are located separately, each from the dots on its own side. If
whole rows were moved, both borders move together from row to row. If not, each border strays only by
the luck of its own dots, and the two have nothing to do with each other. The likeness (correlation)
of the two is 1 if they move together and 0 if they are unrelated.

3. THE STREAK, put back. The dots of the even columns alone give the move of each row. The rows are
moved back by it, and the dots of the odd columns, which were not used, are counted: in the middle
of the streak and in the two dark bands.

GIVEN. The period 12, and that the streak runs in a straight line, whose ends are searched for.

CONTROLS. 1: the other eleven remainders. 2: the borders of the right side in 2,000 random orders,
and 200 pictures made by this program with the same streak but unmoved rows. 3: the rows as they
stand, and moved back by the same moves in a random order.

EXPECTED. 1: remainder 7 for the columns and for the rows. 2: a likeness near 0.7, against 0.3 at
most in random orders and 0.2 in made pictures. 3: the streak becomes brighter and the bands darker,
in the unused dots too. What the streak shows is unknown.

Needs Python 3, numpy and Pillow.
"""
import os
import sys

import numpy as np
from PIL import Image

ROWS, COLUMNS = 250, 1000
USED = np.array([row for row in range(44, ROWS) if row % 12 != 6])     # rows above hold marks
REACH = 70                                         # columns that are read on either side
FREE = np.arange(COLUMNS) % 12 != 6                # columns without the grid


def find_streak(dots):
    """The column of the streak at the top (row 45) and at the bottom, as a straight line."""
    smooth = np.array([np.convolve(dots[max(0, row - 6):row + 7].mean(axis=0),
                                   np.ones(15) / 15, "same") for row in range(44, ROWS)])
    along, best = np.linspace(0, 1, ROWS - 44), None
    for top in range(80, 150, 3):
        for bottom in range(240, 310, 3):
            middle = (top + (bottom - top) * along).astype(int)
            rows = np.arange(len(along))
            contrast = (smooth[rows, middle] - smooth[rows, middle - 26] / 2
                        - smooth[rows, middle + 26] / 2).mean()
            if best is None or contrast > best[0]:
                best = contrast, top, bottom
    return best[1:]


def middle_of(row, streak):
    return int(round(streak[0] + (streak[1] - streak[0]) * (row - 44) / 205))


def border(side):
    """`side` runs from outside to the middle of the streak. The border is the place before which
    20 pixels are darkest and behind which most is bright, compared by their probabilities if a
    band has 2 dots in 100 pixels and the streak 28."""
    sums, places = np.r_[0, np.cumsum(side)], np.arange(20, 66)
    in_band = sums[places] - sums[places - 20]
    score = in_band * np.log(0.02 / 0.28) + (20 - in_band) * np.log(0.98 / 0.72)
    return places[int(np.argmax(score + 1e-6 * places))]


def stray(values):
    """How far each value lies from the average of the 21 around it."""
    smooth = np.convolve(np.pad(values, 10, "reflect"), np.ones(21) / 21, "valid")
    return values - smooth


def both_borders(dots, streak, free):
    left, right = [], []
    for row in USED:
        middle = middle_of(row, streak)
        seen = dots[row] & free
        left.append(border(seen[middle - REACH:middle]))
        right.append(-border(seen[middle:middle + REACH][::-1]))
    return stray(np.array(left, float)), stray(np.array(right, float))


def likeness(one, two):
    return np.corrcoef(one, two)[0, 1]


def made_picture(dots, streak, random):
    """A picture with the same streak whose rows were not moved."""
    away = np.arange(COLUMNS)[None] - np.array([middle_of(row, streak) for row in USED])[:, None]
    share = np.full(dots.shape, 0.15)
    for distance in range(-100, 100):              # the share of dots so far from the streak
        rows, columns = np.nonzero(away == distance)
        free = FREE[columns]
        share[USED[rows], columns] = dots[USED[rows[free]], columns[free]].mean()
    return random.random(dots.shape) < share


def show_grid(name, values):
    """The average of the values for each remainder; `values` begins with number 1."""
    averages = [values[(np.arange(len(values)) + 1) % 12 == rest].mean() for rest in range(12)]
    best = int(np.argmax(averages))
    others = averages[:best] + averages[best + 1:]
    print(f"   {name}: remainder {best} stands out with {averages[best]:.3f}. CONTROL, the other "
          f"eleven: {min(others):.3f} to {max(others):.3f}")


def main(name):
    picture = np.asarray(Image.open(name).convert("RGB")).astype(int)
    if picture.shape[:2] != (ROWS, COLUMNS):
        sys.exit("The picture should have 1,000 x 250 pixels.")
    dots = picture.max(axis=2) > 60
    grey = dots & (np.ptp(picture, axis=2) < 8)
    random = np.random.default_rng(4)

    print("1. the grid")
    show_grid("columns, share of dots", dots[1:].mean(axis=0))
    # The first row was written over the picture later, so it is not counted
    show_grid("rows, dots of gray", np.r_[0, grey[1:][:, FREE].sum(axis=1)])

    streak = find_streak(dots)
    left, right = both_borders(dots, streak, FREE)
    chance = max(likeness(left, random.permutation(right)) for _ in range(2000))
    print(f"2. the streak runs from column {streak[0]} in row 45 to {streak[1]} in row 250")
    print(f"   the two borders move together with a likeness of {likeness(left, right):.2f}")
    print(f"   CONTROL, 2,000 random orders: at most {chance:.2f}")
    made = [likeness(*both_borders(made_picture(dots, streak, random), streak, FREE))
            for _ in range(200)]
    print(f"   CONTROL, 200 made pictures with unmoved rows: middle {np.median(made):.2f}, "
          f"at most {max(made):.2f}")

    even = np.arange(COLUMNS) % 2 == 0
    moves = np.round(sum(both_borders(dots, streak, FREE & even)) / 2).astype(int)
    print("3. dots in 100 pixels of the odd columns   streak   dark bands")
    for title, used in (("the rows as they stand", np.zeros_like(moves)),
                        ("moved back", moves),
                        ("CONTROL, moves in a random order", random.permutation(moves))):
        counts = np.zeros(2)
        pixels = np.zeros(2)
        for row, move in zip(USED, used):
            middle = middle_of(row, streak) + move
            away = np.abs(np.arange(COLUMNS) - middle)
            for part, here in enumerate((away <= 10, (away >= 25) & (away <= 35))):
                here = here & FREE & ~even
                counts[part] += dots[row, here].sum()
                pixels[part] += here.sum()
        print(f"   {title:36}  {counts[0] / pixels[0]:7.1%}  {counts[1] / pixels[1]:9.1%}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    main(sys.argv[1])
