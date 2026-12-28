"""Measures the slanted lines in the picture of BROTHER. Written to be read.

    python3 slanted_lines.py BROTHER-picture.png

The picture, 512 x 512 pixels, is written by picture_size.py from the 32 videos of BROTHER.

WHAT IT SHOWS.
1. The lines of the picture have two directions, 45 and 135 degrees. Turned by 45 degrees, they are
   level and upright.
2. The four corners of the picture are copies of a square in its middle. Without them an octagon is
   left, which covers 83% of the picture.
3. Some lines stand upright if the picture is laid out 511 pixels wide. They are no separate layer
   of that width, but lines at 45 degrees in the square picture.
4. The left and the right edge join only in part.

HOW. 1. The picture is cut into overlapping tiles of 64 pixels, and the strength of the detail along
each of 180 directions is measured in each tile (with a Fourier transform). Details finer than 4
pixels are left out, because a pattern of single dots has slants of its own.
2. Each pixel is compared with the one 256 rows and 256 columns further, in stripes that lie
parallel to the cut corner. Where the copy ends, the likeness falls.
3. A line that leaves the picture at the left edge comes in again at the right edge. If it belongs
to a layer 511 wide it does so in the same row, otherwise one row lower. The ten pixels along the
line on either side of the edge are compared, for several distances in rows.
4. The same is done for four parts of the edge.

GIVEN. The move by half the picture each way in 2; copied_parts.py finds it by itself. The slant of
one pixel a row in 3 and 4.

CONTROLS. 1. The tiles are turned at random against each other, 1,000 times. A direction counts if
it is stronger than in 99% of these cases. For the second direction the first is taken out before.
2. The stripes beyond the end of the copy, further from the corner.
3. The same step at 58 cuts inside the picture, where a line simply goes on one row lower.

EXPECTED. 1. 45 and 136 degrees, each above its control, the second much weaker. 2. The likeness
falls from 0.6 to 0 about 150 pixels from each corner. 3. 0.31 one row lower and 0.07 in the same
row; inside 0.33 and 0.12. 4. No likeness in rows 256 to 319, and 0.34 to 0.37 in the others.
That a level picture was turned to make BROTHER is possible, but not shown here: a drawing made with
slanted lines looks the same.

Needs Python 3, numpy and Pillow.
"""
import os
import sys

import numpy as np
from PIL import Image

SIZE, TILE, STEP, LONG = 512, 64, 32, 10
TURNS = 1000


def smooth(picture, width):
    """The average of the square of `width` pixels around each pixel."""
    for axis in (0, 1):
        picture = sum(np.roll(picture, move, axis)
                      for move in range(-(width // 2), width // 2 + 1)) / width
    return picture


def likeness(one, two):
    return np.corrcoef(one.ravel(), two.ravel())[0, 1]


# ------------------------------------------------------------------ 1: directions

def strength_by_direction(grey):
    """A row of 180 numbers for each tile: how strong the lines along each direction are."""
    down, right = np.meshgrid(np.fft.fftfreq(TILE), np.fft.fftfreq(TILE), indexing="ij")
    # Waves that change along one direction are lines across it. Rows count downwards
    direction = (np.degrees(np.arctan2(-down, right)) + 90) % 180
    waves = np.hypot(down, right)
    window = np.outer(np.hanning(TILE), np.hanning(TILE))
    used = (waves < 1 / 4) & (waves > 3 / TILE)
    # Each wave is counted for the directions within a few degrees of its own
    away = np.abs((direction[used][:, None] - np.arange(180) + 90) % 180 - 90)
    weight = np.exp(-(away / 4) ** 2)
    rows = []
    for top in range(0, SIZE - TILE + 1, STEP):
        for left in range(0, SIZE - TILE + 1, STEP):
            tile = grey[top:top + TILE, left:left + TILE]
            power = np.abs(np.fft.fft2((tile - tile.mean()) * window))[used] ** 2
            power *= waves[used] ** 2                     # coarse waves are always stronger
            row = power @ weight / weight.sum(axis=0)
            rows.append(row / row.mean())
    return np.array(rows)


def strongest(rows, block):
    """The strongest direction, its strength, and what tiles turned at random reach."""
    random = np.random.default_rng(1)
    highest = []
    for _ in range(TURNS):
        turn = random.integers(0, 180, block.max() + 1)[block]
        place = (np.arange(180) + turn[:, None]) % 180
        highest.append(np.take_along_axis(rows, place, axis=1).mean(axis=0).max())
    found = rows.mean(axis=0)
    return found.argmax(), found.max(), np.percentile(highest, 99)


def directions(grey):
    rows = strength_by_direction(grey)
    side = int(np.sqrt(len(rows)))
    # Tiles overlap, so blocks of 4 x 4 neighbouring tiles are turned together
    block = (np.arange(side)[:, None] // 4 * 4 + np.arange(side) // 4).ravel()
    print("1. directions, strength 1 on average")
    first, strength, limit = strongest(rows, block)
    print(f"   strongest: {first} degrees, {strength:.2f}. CONTROL, tiles turned at random: "
          f"{limit:.2f} in 99 of 100 cases")
    # The first direction would raise the limit for all others, so it is taken out
    near = np.abs((np.arange(180) - first + 90) % 180 - 90) <= 15
    rest = rows / rows[:, ~near].mean(axis=1, keepdims=True)
    rest[:, near] = 1
    second, strength, limit = strongest(rest, block)
    print(f"   without it: {second} degrees, {strength:.2f}. CONTROL {limit:.2f}")


# ------------------------------------------------------------------ 2: corners

def corners(detail):
    other = np.roll(detail, (-SIZE // 2, -SIZE // 2), (0, 1))
    rows, columns = np.indices(detail.shape)
    down, right = np.minimum(rows, SIZE - 1 - rows), np.minimum(columns, SIZE - 1 - columns)
    distance = down + right                               # 0 at each corner
    print("2. likeness with the pixel half the picture further, by the distance from the corner")
    found = []
    for begin in range(0, 250, 10):
        stripe = (distance >= begin) & (distance < begin + 10)
        found.append(likeness(detail[stripe], other[stripe]))
    print("   " + "  ".join(f"{10 * k}: {value:.2f}" for k, value in enumerate(found)))
    inside, outside = np.median(found[:12]), np.median(found[18:])
    end = next(k for k, value in enumerate(found) if value < (inside + outside) / 2) * 10
    print(f"   it falls at about {end}. Without the four corners "
          f"{(distance >= end).mean():.0%} of the picture are left")


# ------------------------------------------------------------------ 3 and 4: the edge

def along_line(detail, rows, column, step):
    """The average of the pixels along the lines on either side of a cut left of `column`."""
    right = np.mean([detail[(rows - k) % SIZE, (column + k) % SIZE] for k in range(LONG)], axis=0)
    left = np.mean([detail[(rows + step + k) % SIZE, (column - 1 - k) % SIZE]
                    for k in range(LONG)], axis=0)
    return likeness(right, left)


def edge(detail):
    rows, steps = np.arange(20, 480), range(-3, 5)
    print("3. likeness of the lines on both sides, by how many rows lower they go on")
    print("   left and right edge:  " + "  ".join(
        f"{step}: {along_line(detail, rows, 0, step):.2f}" for step in steps))
    inner = np.array([[along_line(detail, rows, column, step) for step in steps]
                      for column in range(30, 490, 8)])
    print("   CONTROL, cuts inside: " + "  ".join(
        f"{step}: {value:.2f}" for step, value in zip(steps, inner.mean(axis=0))))
    print(f"   one row lower is best at {(inner.argmax(axis=1) == 4).sum()} of {len(inner)} cuts")
    print("4. the same at the edge, one row lower, by parts")
    for begin, end in ((20, 180), (180, 256), (256, 320), (320, 480)):
        found = along_line(detail, np.arange(begin, end), 0, 1)
        print(f"   rows {begin} to {end - 1}: {found:.2f}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    whole = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float).mean(axis=2)
    if whole.shape != (SIZE, SIZE):
        sys.exit(f"This picture is not {SIZE} x {SIZE} pixels. picture_size.py writes it.")
    directions(whole)
    fine = whole - smooth(whole, 9)
    corners(fine)
    edge(fine)
