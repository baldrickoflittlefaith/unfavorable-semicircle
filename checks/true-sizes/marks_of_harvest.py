"""Shows that the first row of HARVEST comes again twice: in its last row and in JALVINSACH.
Written to be read.

    python3 marks_of_harvest.py HARVEST-picture.png JALVINSACH-picture.png

The pictures are written by picture_size.py from the videos.

WHAT IT SHOWS. The first row of HARVEST consists of 700 white and black pixels, called marks here.
1. The last row is the same row turned by 180 degrees, with the colors exchanged.
2. JALVINSACH, posted later, is a field of scattered dots. In its rows 2 to 44 the dots stand
almost only where the marks are black, once the marks are moved sideways. The marks begin again
after the 700th.

GIVEN. That a dot is a pixel in which red, green or blue reaches 50. The sideways moves are found
by the program, for each row by itself.

CONTROLS. For 1, the last row in 10,000 random orders. For 2, all other moves from 40 to the left
to 40 to the right, and the marks in a random order, each row again at its best move.

EXPECTED. 1: 700 of 700 pixels agree, in random order 57% at most. 2: in rows 2 to 29, 3.4% of the
dots lie on white marks; at the next best moves 36%, and with the marks shuffled 43%.

Needs Python 3, numpy and Pillow.
"""
import os
import sys

import numpy as np
from PIL import Image

MOVES = range(-40, 41)


def load(name):
    return np.asarray(Image.open(name).convert("RGB")).astype(int)


def on_white(dots, white):
    """For each move the number of dots of one row that lie on white marks."""
    places = np.flatnonzero(dots)
    return [int(white[(places - move) % len(white)].sum()) for move in MOVES]


def compare(jalvinsach, white):
    """Every row at its best move: dots, dots on white marks there, and the moves."""
    total, hits, next_best, moves = 0, 0, 0, []
    for row in range(1, 29):                                    # rows 2 to 29
        dots = jalvinsach[row].max(axis=1) >= 50
        counts = on_white(dots, white)
        best = int(np.argmin(counts))
        moves.append(MOVES[best])
        total += dots.sum()
        hits += counts[best]
        next_best += min(count for k, count in enumerate(counts) if abs(k - best) > 1)
    return total, hits, next_best, moves


def main(harvest_name, jalvinsach_name):
    harvest, jalvinsach = load(harvest_name), load(jalvinsach_name)
    random = np.random.default_rng(1)
    first, last = harvest[0], harvest[-1]
    white = first.mean(axis=1) > 128
    # In the last row dark yellow stands for black and black for white
    turned = last[::-1].max(axis=1) < 40
    print(f"1. first row: {white.sum()} white and {(~white).sum()} black pixels")
    print(f"   the last row, turned and exchanged, agrees at {(white == turned).sum()} of 700")
    chance = max((white == random.permutation(turned)).mean() for _ in range(10000))
    print(f"   CONTROL, best of 10,000 random orders: {chance:.1%}")

    total, hits, next_best, moves = compare(jalvinsach, white)
    print(f"2. JALVINSACH, rows 2 to 29, {total:,} dots. On white marks: {hits:,}, or "
          f"{hits / total:.1%}")
    print("   moves found, in pixels to the right: " + " ".join(f"{move:+d}" for move in moves))
    print(f"   CONTROL, the best other move of each row: {next_best / total:.1%}")
    _, shuffled, _, _ = compare(jalvinsach, random.permutation(white))
    print(f"   CONTROL, the marks in a random order: {shuffled / total:.1%}; share of white "
          f"marks {white.mean():.1%}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or not all(os.path.isfile(name) for name in sys.argv[1:]):
        sys.exit(__doc__)
    main(*sys.argv[1:])
