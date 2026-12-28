"""Shows that a panel of HARVEST holds a turned copy of itself. Written to be read.

    python3 turned_copy.py HARVEST-picture.png

The picture, 700 x 700 pixels, is written by picture_size.py from the video.

WHAT IT SHOWS. The panel at the top left consists of two pictures. The second stands in every
second pixel of every second row, the first in all others. The second is the first with a copy of
itself laid over it, turned by about 20 degrees. Where the turned copy reaches past the edge of the
panel, the second picture goes on, so the copy was made before the panel was cut out.

HOW. The two pictures are taken apart. Where the first is black, the second can hold only the copy,
and only these places are compared. The first is turned by every angle from 0 to 359 degrees and
moved to every place over the second. LIKENESS is 1 for equal and 0 for unrelated pictures. Then
the angle and the size are fitted finely.

GIVEN. The place of the panel (rows 2 to 319, columns 0 to 373) and that every second pixel of
every second row belongs to the second picture. This was seen in the picture.

CONTROLS. All other angles, and the first picture mirrored.

EXPECTED. 0.77 at 19 or 20 degrees, at most 0.63 more than 5 degrees away, and about 0.5 for the
mirrored picture. With angle and size fitted, the second picture is lit at about half of the places
where the turned copy is lit, and at about 3% where it is black. Where the copy comes from below the
panel, the second picture is lit at 44% of the places; where it comes from left of it, at none.

Needs Python 3, numpy and Pillow. Takes a few minutes.
"""
import os
import sys

import numpy as np
from PIL import Image

SIDE = 300                                                # of the square that holds the turned one
BLACK, LIT = 16, 40


def blur(picture):
    """Softens a picture by about one pixel each way (Gaussian)."""
    weights = np.exp(-np.arange(-4, 5) ** 2 / 2)
    weights /= weights.sum()
    for axis in (0, 1):
        edge = [(4, 4) if a == axis else (0, 0) for a in (0, 1)]
        wide = np.pad(picture, edge, mode="symmetric")
        picture = np.apply_along_axis(np.convolve, axis, wide, weights, "valid")
    return picture


def sources(shape, angle, size):
    """For each pixel of the turned picture, the place in the first picture it comes from."""
    turn = np.radians(angle)
    down, right = np.indices((SIDE, SIDE)) - (SIDE / 2 - 0.5)
    return ((np.cos(turn) * down - np.sin(turn) * right) / size + shape[0] / 2 - 0.5,
            (np.sin(turn) * down + np.cos(turn) * right) / size + shape[1] / 2 - 0.5)


def turned(picture, angle, size=1.0):
    """The picture turned, and which of its pixels are known."""
    down, right = sources(picture.shape, angle, size)
    known = ((down >= 0) & (down < picture.shape[0] - 1)
             & (right >= 0) & (right < picture.shape[1] - 1))
    down, right = np.where(known, down, 0), np.where(known, right, 0)
    y, x = down.astype(int), right.astype(int)
    v, u = down - y, right - x
    values = ((1 - v) * ((1 - u) * picture[y, x] + u * picture[y, x + 1])
              + v * ((1 - u) * picture[y + 1, x] + u * picture[y + 1, x + 1]))
    return values * known, known.astype(float)


class Target:
    """The second picture with its places, prepared so that all moves are tried at once."""

    def __init__(self, picture, used, least):
        self.shape = (picture.shape[0] + SIDE, picture.shape[1] + SIDE)
        self.least, picture = least, picture * used
        self.parts = [np.fft.rfft2(part, self.shape) for part in (used, picture, picture ** 2)]

    def best_move(self, moved, known):
        """The highest likeness over the places used in both, and the move."""
        def over(part, k):
            return np.fft.irfft2(np.conj(np.fft.rfft2(part, self.shape)) * self.parts[k],
                                 self.shape)
        count = np.maximum(over(known, 0), 1e-6)
        one, two = over(moved, 0), over(known, 1)
        both = over(moved, 1) - one * two / count
        spread = ((over(moved ** 2, 0) - one ** 2 / count)
                  * (over(known, 2) - two ** 2 / count))
        likeness = np.where(count >= self.least, both / np.sqrt(np.maximum(spread, 1e-9)), -1)
        place = np.unravel_index(likeness.argmax(), self.shape)
        return likeness[place], [k if k < self.shape[a] - SIDE else k - self.shape[a]
                                 for a, k in enumerate(place)]


def main(name):
    whole = np.asarray(Image.open(name).convert("RGB")).astype(float)
    if whole.shape != (700, 700, 3):
        sys.exit(f"{name!r} is not 700 x 700 pixels. picture_size.py writes it.")
    cells = whole[2:320, 0:374].reshape(159, 2, 187, 2, 3)
    first = (cells[:, 0, :, 0] + cells[:, 0, :, 1] + cells[:, 1, :, 0]) / 3
    second = cells[:, 1, :, 1]
    black = first.max(axis=2) < BLACK
    lit = second.max(axis=2) > LIT
    print(f"the first picture is black at {black.mean():.0%} of its places; there the second is "
          f"lit at {lit[black].mean():.0%}")

    grey = first.mean(axis=2)
    share = blur(black.astype(float))
    behind = blur(second.mean(axis=2) * black) / np.maximum(share, 1e-3)
    used = (black & (share > 0.3)).astype(float)
    target = Target(behind, used, 0.35 * used.sum())
    for title, picture in (("as it is", grey), ("CONTROL, mirrored", grey[:, ::-1])):
        soft = blur(picture)
        found = np.array([target.best_move(*turned(soft, angle))[0] for angle in range(360)])
        best = found.argmax()
        far = np.abs((np.arange(360) - best + 180) % 360 - 180) > 5
        print(f"{title}: best {found[best]:.2f} at {best} degrees; "
              f"more than 5 degrees away {found[far].max():.2f} at most")
        if title == "as it is":
            angle = best

    soft = blur(grey)
    _, angle, size, move = max(
        ((likeness, a, s, tuple(at)) for a in np.arange(angle - 2, angle + 3.1, 0.5)
         for s in np.arange(0.97, 1.06, 0.01)
         for likeness, at in [target.best_move(*turned(soft, a, s))]), key=lambda x: x[0])
    print(f"fitted: {angle:.1f} degrees, size {size:.2f}")

    # Lay the turned copy in its place, and see what stands in the second picture there
    copy, known = turned(grey, angle, size)
    down, right = sources(grey.shape, angle, size)
    rows, columns = np.indices(black.shape)
    y, x = rows - move[0], columns - move[1]
    inside = (y >= 0) & (y < SIDE) & (x >= 0) & (x < SIDE)
    y, x = np.where(inside, y, 0), np.where(inside, x, 0)
    there = inside & (known[y, x] > 0) & black
    bright = copy[y, x]
    print(f"where the first is black and the copy known, {there.sum():,} places: the second is lit "
          f"at {lit[there & (bright > LIT)].mean():.0%} where the copy is lit, "
          f"at {lit[there & (bright < 2)].mean():.1%} where it is black")
    for title, past in (("below", down[y, x] > grey.shape[0]), ("above", down[y, x] < -1),
                        ("left of", right[y, x] < -1), ("right of", right[y, x] > grey.shape[1])):
        there = inside & black & past
        if there.sum() > 200:
            print(f"where the copy comes from {title} the panel: {there.sum():,} places, "
                  f"the second is lit at {lit[there].mean():.0%}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    main(sys.argv[1])
