"""Shows that a part of the video DUAL stands in the picture of GOLDEN. Written to be read.

    python3 dual_in_golden.py GOLDEN-picture.png "DUAL 0.webm" "DUAL 1.webm" ... "DUAL 9.webm"

GOLDEN-picture.png is written by picture_size.py from the video GOLDEN. The ten videos of DUAL are
named in the order of their numbers.

WHAT IT SHOWS. In the top right of GOLDEN lie stripes, in every second row and every second column.
The program predicts from DUAL alone which of these pixels are black and which are lit.

THE RULE. DUAL shows every color in two frames. One frame of each pair, laid out in rows of 769,
gives a picture of the size of GOLDEN. The pixel in row r and column c of GOLDEN belongs to row r
and column 1152 - c of DUAL, so DUAL is flipped left for right. If the green of DUAL is below 160,
the pixel is black, otherwise it is lit.

GIVEN. The rule. It was found by inspection, so the program tests how well it does, and the
controls show whether another rule would do as well.

CONTROLS. DUAL not flipped; DUAL moved by 1, 2, 5 and 50 rows; DUAL moved by one column.

EXPECTED. In place 88% of the pixels are right, at a likeness (correlation) of 0.73. One row lower it
is 0.55 and five rows lower 0.24, so the place is exact. Not flipped it is still 0.67, because
DUAL is nearly the same from left and right here; the flip rests on this smaller difference. One
column to the side changes little, because DUAL changes slowly along its rows. About one stripe
pixel in seven is black where the rule wants a lit one, for a reason that is not known.

Needs Python 3, numpy, Pillow and ffmpeg. The videos are fetched with get_files.py and files.tsv;
DUAL has 370 MB.
"""
import os
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image

SIDE = 769                                             # GOLDEN is 769 x 769 pixels
ROWS = np.arange(175, 376, 2)                          # the odd rows that hold the stripes
COLUMNS = np.arange(385, 768, 2)                       # the odd columns
BLACK_BELOW = 160                                      # of DUAL's green, from 0 to 255
LIT = 40                                               # a pixel of GOLDEN counts as lit from here


def read_colours(video):
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0", "-fps_mode",
               "passthrough", "-vf", "scale=1:1:flags=area", "-pix_fmt", "rgb24", "-f",
               "rawvideo", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read the pictures of {video!r}.")
    return np.frombuffer(result.stdout, np.uint8).reshape(-1, 3)


def compare(golden, dual, title, flipped=True, rows_down=0, columns_right=0):
    """How many pixels the rule gets right when DUAL is laid at this place."""
    columns = 1152 - COLUMNS if flipped else COLUMNS
    green = dual[np.ix_((ROWS + rows_down) % SIDE, (columns + columns_right) % SIDE)][:, :, 1]
    predicted = green >= BLACK_BELOW
    seen = golden[np.ix_(ROWS, COLUMNS)].max(axis=2) >= LIT
    likeness = np.corrcoef(predicted.ravel(), seen.ravel())[0, 1]
    print(f"   {title}: {(predicted == seen).mean():6.1%} right, likeness {likeness:.2f}")


def main(picture, videos):
    golden = np.asarray(Image.open(picture).convert("RGB"))
    colours = np.concatenate([read_colours(video) for video in videos])
    print(f"DUAL: {len(colours):,} frames in {len(videos)} videos")
    one_of_two = colours[::2]
    if len(one_of_two) < SIDE * SIDE:
        sys.exit("All ten videos are needed, and in the order of their numbers.")
    dual = one_of_two[:SIDE * SIDE].reshape(SIDE, SIDE, 3)
    print(f"{len(ROWS) * len(COLUMNS):,} pixels of GOLDEN compared with DUAL")
    compare(golden, dual, "in place, by the rule    ")
    compare(golden, dual, "CONTROL, not flipped     ", flipped=False)
    for rows in (1, 2, 5, 50):
        compare(golden, dual, f"CONTROL, {rows:2d} rows lower    ", rows_down=rows)
    compare(golden, dual, "one column further right ", columns_right=1)


if __name__ == "__main__":
    if len(sys.argv) < 3 or not all(os.path.isfile(name) for name in sys.argv[1:]):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    main(sys.argv[1], sys.argv[2:])
