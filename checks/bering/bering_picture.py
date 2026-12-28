"""Shows that the video BERING is a picture of 277 x 58 pixels, one in each frame. Written to be
read.

    python3 bering_picture.py ♐BERING-8MaRI8iq-iA.webm

HOW. Each frame becomes one color. A pixel resembles the one beneath it, so the brightness of all
pixels is compared with that of the pixels so many places later, for every distance from 20 to 831.
The likeness (correlation) is 1 if they are the same and 0 if unrelated. The distance that fits
best is the length of a row.

GIVEN. Nothing. The program finds the length itself.

CONTROLS. The other distances. The same with the frames in random order.

EXPECTED. 16,066 frames = 277 x 58 exactly. Likeness 0.93 at 277 (0.94 if the three colors are
compared instead of the brightness), less one place off, and about 0 in random order.

WHAT IT DOES NOT SHOW. Who made the video. It was posted by a member of the community and is not
one of the original series, although it is built in the same way.

WRITES BERING-picture.png, eight times enlarged. Needs Python 3, numpy, Pillow and ffmpeg, and
video_steps.py in the same folder.
"""
import sys

import numpy as np
from PIL import Image

from video_steps import beneath, check_files, colours, laid_out

DISTANCES = range(20, 832)


def main(video):
    pixels = colours(video)
    bright = pixels.mean(axis=1)
    fits = {distance: beneath(bright, distance) for distance in DISTANCES}
    row = max(fits, key=fits.get)
    print(f"{len(pixels):,} frames. The best row length is {row}: {len(pixels) / row:g} rows")
    others = [fit for distance, fit in fits.items() if min(distance % row, -distance % row) > 12]
    shuffled = np.random.default_rng(1).permutation(bright)
    print(f"likeness {fits[row]:.2f}. CONTROLS: one place off {max(fits[row - 1], fits[row + 1]):.2f}, "
          f"middle one of {len(others)} distances far from it {np.median(others):.2f}, "
          f"frames in random order {beneath(shuffled, row):+.2f}")
    picture = laid_out(pixels, row).round().astype(np.uint8)
    Image.fromarray(picture).resize((8 * row, 8 * len(picture)), 0).save("BERING-picture.png")
    print("wrote BERING-picture.png")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
