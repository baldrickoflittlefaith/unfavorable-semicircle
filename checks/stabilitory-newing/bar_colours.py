"""Tests whether three of the numbers behind the bars of ⊕RATE belong to one picture, and whether
they could be three copies of one gray picture. Written to be read.

    python3 bar_colours.py RATE.webm

THE BACKGROUND. bars.py shows that 37 hidden numbers, called number 2 to 38, stand behind the 50
bars of a frame. Each bar shows the smallest number of a run. A number is therefore at least as
high as every bar whose run holds it; the highest of these bars is called its LEAST VALUE. It is
the true value where a bar can show no other number of its run.

THE TESTS
  1. WHICH NUMBERS CARRY A PICTURE? In a picture a pixel resembles the one above, 128 readings
     earlier. For each of the 37 numbers the least values are compared in this way. A long run mixes
     several numbers, so a number that is only a neighbor of a picture number can look like one.
     Therefore only readings are taken in which a bar shows the number's true value for certain.
  2. ONE PICTURE? The least values of numbers 3, 8 and 19 are averaged in squares of 8 x 8 pixels
     and compared. CONTROL: one of the pictures moved by whole squares.
  3. THREE COPIES? If all three numbers were copies of one gray picture, number 8 could never be
     surely higher than number 3. Counted where number 3 is between 6 and 15: how often is the least
     value of number 8 or 19 higher by 5 or more?

EXPECTED. Numbers 3, 8 and 19 resemble the row above, at 58, 6.4 and 4.3 times the usual size of
chance, and no other number above 1.9 times. Their pictures agree at 0.87 to 0.93, and moved at
0.63 at most. Number 8 is surely higher than number 3 in 22% of 859 pixels, which excludes copies.

WHAT FOLLOWS. Three numbers for each pixel, of one picture but not equal: very likely red, green
and blue. Which is which is assumed. Three differently processed versions of one gray picture are
not excluded. The colors shown on the wiki are estimated for most pixels; this program does
not repeat that.

Needs Python 3, numpy, Pillow, ffmpeg, and bars.py in the same folder.
"""
import os
import sys

import numpy as np

from bars import SERIES, averaged, drop_empty_end, likeness, read_bars, runs

STEP, SIDE, SQUARE = SERIES["RATE"]
PICTURE = (3, 8, 19)


def least_values(bars):
    """For each number and reading the highest bar that it can't be below, and whether some bar
    shows this number and no other one."""
    rule = runs()
    least = np.full((39, len(bars)), -1)
    for bar, run in enumerate(rule, 1):
        least[run] = np.maximum(least[run], bars[:, bar])
    certain = np.zeros(least.shape, bool)
    for bar, run in enumerate(rule, 1):
        reaches = least[run] == bars[:, bar]
        certain[run] |= reaches & (reaches.sum(axis=0) == 1)
    return least, certain


def with_the_one_above(values, known):
    both = known[SIDE:] & known[:-SIDE]
    if both.sum() < 200:
        return np.nan, both.sum()
    return likeness(values[SIDE:][both], values[:-SIDE][both]), both.sum()


def main(video):
    bars = drop_empty_end(read_bars(video, STEP))
    if len(bars) != SIDE * SIDE:
        sys.exit(f"{len(bars):,} sets of bars were read, and not {SIDE * SIDE:,}.")
    least, certain = least_values(bars)

    print("1. EACH NUMBER AND THE SAME NUMBER ONE ROW EARLIER, where both are certain")
    found = {}
    for number in range(2, 39):
        value, pairs = with_the_one_above(least[number], certain[number])
        if np.isfinite(value):
            found[number] = (value, value * np.sqrt(pairs))
    order = sorted(found, key=lambda number: -found[number][1])
    for number in order[:6]:
        print(f"   number {number:2d}: likeness {found[number][0]:5.2f}, "
              f"{found[number][1]:5.1f} times the usual size of chance")
    print(f"   {len(found)} of 37 numbers have enough certain pairs")

    print("\n2. ONE PICTURE? Likeness in squares of 8 x 8 pixels")
    small = {number: averaged(least[number], SIDE, SQUARE) for number in PICTURE}
    for one, other in ((3, 8), (3, 19), (8, 19)):
        moved = [likeness(small[one].ravel(), np.roll(small[other], (down, right), (0, 1)).ravel())
                 for down in range(16) for right in range(16) if down or right]
        value = likeness(small[one].ravel(), small[other].ravel())
        print(f"   numbers {one} and {other}: {value:.2f}; CONTROL, moved: {max(moved):.2f} at most")

    print("\n3. THREE COPIES?")
    third = least[3]
    here = (third >= 6) & (third <= 15)
    print(f"   {here.sum()} pixels with number 3 between 6 and 15. Surely higher by 5 or more:")
    for number in (8, 19):
        print(f"   number {number}: {(least[number][here] >= third[here] + 5).mean():.0%}   "
              "(a copy: 0%)")
    all_three = certain[list(PICTURE)].all(axis=0)
    print(f"\nAll three numbers are certain in {all_three.mean():.0%} of the pixels.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r} here.")
    main(sys.argv[1])
