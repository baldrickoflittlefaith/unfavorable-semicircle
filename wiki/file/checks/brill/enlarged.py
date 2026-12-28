"""Shows that the picture of BRILL was enlarged from a smaller one. Written to be read.

    python3 enlarged.py june_22_brill_composite.jpg

The picture was posted in 2022 by the probable creator and is in the community's wiki. It shows the
whole picture of the series BRILL, 1,000 x 1,000 pixels.

HOW. If a picture is enlarged, its details no longer fall on whole pixels. BRILL's details have
borders every 4 pixels of the smaller picture. Between which columns the brightness changes is
counted. The changes then come in a rhythm, and its period tells the width of the smaller picture:
4 x 1,000 divided by the period. The same is done for the rows. The strongest rhythm between 4 and
5 pixels is measured, and its error by drawing 40 strips of the picture again at random.

GIVEN. That the borders lie 4 pixels apart. The program cannot tell a smaller picture with borders
every 4 pixels from one of twice the size with borders every 8. The rhythm of 8 pixels that the
JPEG format leaves is taken out before.

CONTROLS. 1. Pictures made here with borders every 4 pixels, of sizes chosen at random, enlarged to
1,000 x 1,000 and stored as JPEG. The program must find their sizes. 2. BRILL itself with its
columns, and then its rows, in random order.

EXPECTED. 907 x 905 pixels, with an error of about 0.1. The strength is 9 to 12 and at
most 4 in random order. The sizes of the made pictures are found to within a pixel.
The smaller picture itself could not be recovered, so this result is very likely, not proven.

Needs Python 3, numpy and Pillow.
"""
import io
import os
import sys

import numpy as np
from PIL import Image

SIZE, BORDER, STRIPS, CHANGE = 1000, 4, 40, 12
SIZES = np.arange(800, 1000, 0.02)                        # that are tried
WAVES = np.exp(-2j * np.pi * np.outer(SIZES / SIZE / BORDER, np.arange(SIZE - 1)))


def even_out(counts):
    """Takes out slow changes and the rhythm of 8 pixels, and brings the length to 1."""
    wide = np.pad(counts.astype(float), 15, mode="reflect")
    left = counts - np.convolve(wide, np.ones(31) / 31, "valid")
    for place in range(8):
        left[place::8] -= left[place::8].mean()
    return left / np.sqrt((left ** 2).sum())


def rhythm(strips):
    strength = np.abs(WAVES @ even_out(strips.sum(axis=0)))
    return SIZES[strength.argmax()], strength.max()


def measure(grey):
    """The size of the smaller picture across the columns, its error, and the strength."""
    changes = np.abs(np.diff(grey, axis=1)) > CHANGE
    strips = np.array([part.sum(axis=0) for part in np.array_split(changes, STRIPS)])
    size, strength = rhythm(strips)
    random = np.random.default_rng(1)
    again = [rhythm(strips[random.integers(0, STRIPS, STRIPS)])[0] for _ in range(50)]
    return size, np.std(again), strength


def report(title, grey):
    for name, turned in (("width", grey), ("height", grey.T)):
        size, error, strength = measure(turned)
        print(f"{title}, {name}: {size:.2f}, error {error:.2f}, strength {strength:.1f}")


def made_picture(random, width, height):
    """Colored cells of 4 x 4 pixels, enlarged and stored as JPEG."""
    cells = random.integers(0, 256, (height // BORDER + 1, width // BORDER + 1), np.uint8)
    small = np.kron(cells, np.ones((BORDER, BORDER), np.uint8))[:height, :width]
    file = io.BytesIO()
    Image.fromarray(small).resize((SIZE, SIZE), Image.BILINEAR).save(file, "JPEG", quality=85)
    return np.asarray(Image.open(file)).astype(float)


def main(brill):
    picture = np.asarray(Image.open(brill).convert("L")).astype(float)
    if picture.shape != (SIZE, SIZE):
        sys.exit(f"{brill!r} is not {SIZE} x {SIZE} pixels.")
    report("BRILL", picture)
    random = np.random.default_rng(2)
    print("\nCONTROL 1, pictures made here")
    for _ in range(3):
        width, height = random.integers(820, 980, 2)
        report(f"   {width} x {height}", made_picture(random, width, height))
    print("CONTROL 2")
    order = random.permutation(SIZE)
    report("   BRILL in random order", picture[order][:, order])


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    main(sys.argv[1])
