"""Shows that a picture holds a copy of a part of itself. Written to be read.

    python3 copied_parts.py BROTHER-picture.png       a square that stands in the picture twice
    python3 copied_parts.py LOYAL-picture.png         a pattern that comes again after 64 rows
    python3 copied_parts.py LOCK-picture.png          the colors, turned by a quarter

The pictures are written by picture_size.py from the videos.

HOW. The picture, or the picture turned by a quarter, is laid on itself. It is then moved by every
number of rows and columns; what leaves at one edge comes in again at the other. For each move the
likeness (correlation) of the two is calculated, which is 1 if they are the same and 0 if they are
unrelated. If a part was copied, one move stands out from all others.
Neighboring pixels are alike in every picture, so only the difference of each pixel from the
average of its four neighbors is compared.

GIVEN. For LOCK, that red minus green is compared, and that a quarter turn is tried. The move is
not given.

CONTROL. All other moves, and the picture turned by a half (LOCK) or upside down (the others).

EXPECTED. BROTHER: the best move is 256 rows and 256 columns, half the picture each way. The
likeness is high inside a square that stands on its corner in the middle, and falls at its edge.
LOYAL: the best two moves are 128 and 64 rows, each with 0 columns, so a strip of 64 rows stands in
the picture four times. LOCK: no move at all, so the copy is turned exactly about the middle.
The likeness is small in LOCK and LOYAL, because the copy is mixed into the picture. What counts is
that it stands far above that of all other moves.

Needs Python 3, numpy and Pillow.
"""
import os
import sys

import numpy as np
from PIL import Image

NEAR = 8                             # moves by fewer rows and columns compare neighbours


def details(picture):
    """What each pixel adds to its surroundings, with the average 0 and the spread 1."""
    around = sum(np.roll(picture, move, axis) for axis in (0, 1) for move in (1, -1)) / 4
    result = picture - around
    return (result - result.mean()) / result.std()


def all_moves(one, other):
    """The likeness for every move of `other`, as a table of rows and columns moved."""
    return np.fft.irfft2(np.fft.rfft2(one) * np.conj(np.fft.rfft2(other)), one.shape) / one.size


def describe(title, table, without_near):
    """Prints the best move, how far it stands above the others, and the next best."""
    rows, columns = table.shape
    down = np.minimum(np.arange(rows), rows - np.arange(rows))[:, None]
    right = np.minimum(np.arange(columns), columns - np.arange(columns))[None]
    if without_near:
        table = np.where((down < NEAR) & (right < NEAR), 0, table)
    place = np.unravel_index(table.argmax(), table.shape)
    best = table[place]
    print(f"   {title}: best move {place[0]} rows, {place[1]} columns, likeness {best:.3f}, "
          f"{best / table.std():.0f} times the usual size")
    # A move there and the same move back are one and the same, so both are taken out
    others, next_best = table.copy(), []
    for _ in range(4):
        r, c = np.unravel_index(others.argmax(), table.shape)
        next_best.append(f"{r} and {c} ({others[r, c]:.3f})")
        for sign in (1, -1):
            others[np.ix_((sign * r + np.arange(-2, 3)) % rows,
                          (sign * c + np.arange(-2, 3)) % columns)] = 0
    print("      the next moves, rows and columns: " + ", ".join(next_best[1:]))
    return place


def inside_the_square(one, move):
    """The likeness at this move in rings, each a square on its corner around the middle."""
    product = one * np.roll(one, move, (0, 1))
    rows, columns = one.shape
    y, x = np.mgrid[:rows, :columns]
    ring = (abs(y - rows / 2) + abs(x - columns / 2)).astype(int) // 25
    print("   likeness at this move, by the distance from the middle (rows plus columns)")
    for k in range(10):
        value = product[ring == k].mean()
        print(f"      {25 * k:3d} to {25 * k + 24:3d}  {value:5.2f}  {'#' * int(max(value, 0) * 60)}")


def main(file_name):
    picture = np.asarray(Image.open(file_name).convert("RGB")).astype(float)
    print(f"{file_name}: {picture.shape[0]} rows, {picture.shape[1]} columns")
    if "LOCK" in file_name:
        colour = details(picture[:, :, 0] - picture[:, :, 1])
        describe("turned by a quarter", all_moves(colour, np.rot90(colour)), False)
        describe("CONTROL, turned by a half", all_moves(colour, colour[::-1, ::-1]), False)
        return
    bright = details(picture.mean(axis=2))
    move = describe("the picture on itself", all_moves(bright, bright), True)
    describe("CONTROL, the picture upside down", all_moves(bright, bright[::-1]), False)
    if "BROTHER" in file_name:
        inside_the_square(bright, move)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    main(sys.argv[1])
