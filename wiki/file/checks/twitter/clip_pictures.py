"""Puts the clips of a Twitter series together to one picture, and measures how wide it is.

    python3 clip_pictures.py EL FOLDER      EL, and the folder with its clips
    likewise for RIA, LEE, CAB and MUL

WHAT IT SHOWS. Each clip of these series has one plain color. Laid out in the order of the numbers
in their names, a fixed count of clips to a row, the colors form a picture. The program finds that
count and writes the picture.

HOW. In a picture, a pixel usually resembles the one directly above it. For every possible row
length, each clip is therefore compared with the one a full row earlier. The LIKENESS (correlation)
is 1 for identical colors and about 0 for unrelated ones. The right length should stand out.

CONTROL. The same colors in random order, at all the same lengths. No length should stand out.

NEEDED. Python 3, numpy, Pillow, ffmpeg and the clips, which the wiki's page "Downloading the
videos" explains (python3 get_files.py clips.tsv el). Nothing is downloaded here.

EXPECTED. EL 70 clips to a row, RIA 25, LEE 128. CAB and MUL are weak: CAB is best at 64, which is
two rows of 32, and MUL's 64 is hardly above its rivals. Their widths rest on the count of
their numbers, 32 x 32 and 64 x 64.
"""
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

# name: count of numbers in the series, shortest and longest row tried, row length on the wiki
SERIES = {
    "EL": (4891, 20, 200, 70),
    "RIA": (625, 10, 100, 25),
    "LEE": (16384, 20, 300, 128),
    "CAB": (1024, 10, 140, 32),
    "MUL": (4096, 20, 200, 64),
}
NOT_HELD = (150, 20, 20)                                    # dark red, for clips that are lost


def read_colour(clip):
    """The color of the first frame. The median of its 2,500 pixels ignores the stray dots."""
    command = ["ffmpeg", "-v", "error", "-threads", "1", "-i", clip, "-frames:v", "1",
               "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    frame = subprocess.run(command, stdout=subprocess.PIPE, check=True).stdout
    return np.median(np.frombuffer(frame, np.uint8).reshape(-1, 3), axis=0)


def read_series(name, folder, count):
    """One row for each number: red, green, blue. A number without a clip stays empty (nan)."""
    colours = np.full((count, 3), np.nan)
    for file in sorted(os.listdir(folder)):
        found = re.match(rf"\W*{name} (\d+)\b.*\.mp4$", file)
        if found and int(found[1]) < count:
            colours[int(found[1])] = read_colour(os.path.join(folder, file))
    return colours


def likeness(colours, row):
    """Correlation of each clip with the one a row earlier, averaged over red, green and blue."""
    below, above = colours[row:], colours[:-row]
    both = ~np.isnan(below[:, 0]) & ~np.isnan(above[:, 0])
    if both.sum() < 20:
        return 0.0
    return np.mean([np.corrcoef(below[both, c], above[both, c])[0, 1] for c in range(3)])


def compare_lengths(colours, shortest, longest):
    return {row: likeness(colours, row) for row in range(shortest, longest + 1)}


def report(title, scores, row):
    best = sorted(scores, key=scores.get, reverse=True)[:5]
    print(title)
    print("   best row lengths:", ", ".join(f"{n} ({scores[n]:.2f})" for n in best))
    print(f"   {row - 1}, {row} and {row + 1}: " +
          ", ".join(f"{scores[n]:.2f}" for n in (row - 1, row, row + 1)))


def shuffled(colours):
    """The clips that are held change places among themselves; the gaps stay where they are."""
    result, held = colours.copy(), ~np.isnan(colours[:, 0])
    result[held] = np.random.default_rng(1).permutation(colours[held])
    return result


def write_picture(colours, row, name):
    rows = -(-len(colours) // row)
    picture = np.zeros((rows * row, 3), np.uint8)
    picture[:len(colours)] = np.where(np.isnan(colours), NOT_HELD, colours)
    image = Image.fromarray(picture.reshape(rows, row, 3))
    image.resize((row * 6, rows * 6), Image.Resampling.NEAREST).save(f"{name}.png")
    print(f"\nwrote {name}.png: {row} clips to a row. Dark red marks clips that are not held")


def main(name, folder):
    count, shortest, longest, row = SERIES[name]
    colours = read_series(name, folder, count)
    held = int((~np.isnan(colours[:, 0])).sum())
    if held < 50:
        sys.exit(f"Only {held} clips of {name} are in {folder!r}. Their names begin with ♐{name}")
    print(f"{name}: {held:,} clips held, of the numbers 0 to {count - 1:,}")
    side = int(count ** 0.5)
    if side * side == count:
        print(f"The {count:,} numbers fill a square of {side} x {side}")
    report("In the order of the numbers", compare_lengths(colours, shortest, longest), row)
    report("CONTROL, the same colors in random order",
           compare_lengths(shuffled(colours), shortest, longest), row)
    write_picture(colours, row, name)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1].upper() not in SERIES:
        sys.exit(print(__doc__))
    if not os.path.isdir(sys.argv[2]):
        sys.exit(f"There is no folder {sys.argv[2]!r}. Without arguments the program prints help.")
    main(sys.argv[1].upper(), sys.argv[2])
