"""Finds the picture in videos of the second Twitter account, in which some frames are repeats.

    python3 repeats_out.py "♐FMI 0.mp4" "♐FMI 1.mp4" ...      FMI, all 16 videos: FMI*.mp4 on Linux
    python3 repeats_out.py REVI.mp4                           REVI
    python3 repeats_out.py "STRAND 0.webm" "STRAND 1.webm"    likewise for other videos of this kind

WHAT IT SHOWS. Each frame has one plain color and is one pixel of a picture. The picture was made
at 25 frames a second and saved at 30, so one frame in six is a copy of the one before. With the
copies left in, the rows of the picture do not lie under each other.

STEP 1 counts, for each of the six places in a group of six frames, how much the color differs
from that of the frame before. At one place it hardly does. That place is left out.
STEP 2 compares each pixel with the one a full row later, for every row length. The LIKENESS is
1 for identical colors and about 0 for unrelated ones. Only pixels of the same video are
compared, so the order of the videos has no influence. A picture with level bands is alike at all
lengths; then the length that stands out above the average of its two neighbors counts.
STEP 3, for several videos: joins them, exchanges every two of them in turn, and looks which order
makes the rows fit best.

CONTROLS. Step 2 with the copies left in, and with the pixels in random order.
In random order the likeness falls, and only that is to be compared. The amount by which a length
"stands out" is no less there than in the picture, because neighboring lengths are then unrelated.

NEEDED. Python 3, numpy, Pillow, ffmpeg and the videos. Nothing is downloaded here.

EXPECTED. FMI: row length 78, 7,176 pixels = 78 x 92, and FMI 14 and 15 exchanged. REVI: 1,024
pixels, which are 32 x 32, and 32 stands out most. The rows of REVI are a weak sign: if a length
is compared with the higher of its two neighbors and not with their average, 46 comes before 32.
Its count is the strong sign. STRAND 0 and 1: 599.
"""
import itertools
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

LONGEST_ROW = 700
FEWEST_PAIRS = 800                       # a likeness from fewer pairs of pixels means little


def read_colours(video):
    """One color for each frame: the median of its middle, which ignores stray dots. Copies from
    YouTube can have black borders, so a third is left out on every side.
    """
    size = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=width,height", "-of", "csv=p=0", video],
                          stdout=subprocess.PIPE, check=True, text=True).stdout
    width, height = (int(number) for number in size.strip().split(",")[:2])
    process = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-vf",
                                "setpts=N/30/TB", "-fps_mode", "passthrough", "-pix_fmt",
                                "rgb24", "-f", "rawvideo", "-"],
                               stdout=subprocess.PIPE)
    colours = []                                       # one frame at a time, to save memory
    while len(frame := process.stdout.read(width * height * 3)) == width * height * 3:
        picture = np.frombuffer(frame, np.uint8).reshape(height, width, 3)
        middle = picture[height // 3:-(height // 3), width // 3:-(width // 3)]
        colours.append(np.median(middle.reshape(-1, 3), axis=0))
    return np.array(colours)


def remove_repeats(colours, name):
    """Leaves out the place in every six at which the color hardly ever changes."""
    change = np.abs(np.diff(colours, axis=0)).mean(axis=1)
    places = np.arange(1, len(colours)) % 6
    changes = [change[places == place].mean() for place in range(6)]
    repeat = int(np.argmin(changes))
    print(f"   {name}: {len(colours)} frames; average change at place 0 to 5:",
          " ".join(f"{amount:.2f}" for amount in changes))
    if sorted(changes)[1] < 3 * changes[repeat]:
        print("      no place stands out, so nothing is left out")
        return colours
    keep = np.arange(len(colours)) % 6 != repeat
    keep[0] = True
    return colours[keep]


def likeness(videos, row):
    """Correlation of the pixels with those a row later, inside each video, for all colors."""
    long_enough = [video for video in videos if len(video) > row]
    above = np.concatenate([video[:-row] for video in long_enough])
    below = np.concatenate([video[row:] for video in long_enough])
    above, below = above - above.mean(axis=0), below - below.mean(axis=0)
    return (above * below).sum() / np.sqrt((above ** 2).sum() * (below ** 2).sum())


def compare_lengths(videos, title):
    rows = [row for row in range(8, LONGEST_ROW)
            if sum(max(0, len(video) - row) for video in videos) >= FEWEST_PAIRS]
    scores = np.array([likeness(videos, row) for row in rows])
    stands_out = np.full(len(scores), -9.0)
    stands_out[1:-1] = scores[1:-1] - (scores[:-2] + scores[2:]) / 2
    print(f"   {title}")
    for name, values in (("highest likeness:", scores), ("stands out most: ", stands_out)):
        order = np.argsort(-values)[:5]
        print("      " + name, ", ".join(f"{k + 8} ({values[k]:.3f})" for k in order))
    # two or three rows stand out as well as one, so the shortest of nearly equal lengths is taken
    return int(np.argmax(stands_out > 0.9 * stands_out.max())) + 8


def best_order(videos, row):
    """Tries every exchange of two videos. The rows fit best in the right order."""
    def joined(order):
        return likeness([np.concatenate([videos[k] for k in order])], row)
    usual = tuple(range(len(videos)))
    orders = [usual]
    for one, other in itertools.combinations(usual, 2):
        order = list(usual)
        order[one], order[other] = other, one
        orders.append(tuple(order))
    scores = {order: joined(order) for order in orders}
    ranking = sorted(orders, key=scores.get, reverse=True)
    print(f"\n3. THE ORDER, {len(orders)} tried. As numbered: {scores[usual]:.3f}")
    for order in ranking[:3]:
        moved = [str(k) for k in usual if order[k] != k]
        print(f"   {scores[order]:.3f} with", " and ".join(moved) + " exchanged" if moved
              else "the order of the numbers")
    return [videos[k] for k in ranking[0]]


def write_picture(pixels, row):
    rows = len(pixels) // row
    image = Image.fromarray(pixels[:rows * row].reshape(rows, row, 3).astype(np.uint8))
    scale = max(1, 600 // row)
    image.resize((row * scale, rows * scale), Image.Resampling.NEAREST).save("picture.png")
    print(f"\n{len(pixels):,} pixels are {len(pixels) / row:.2f} rows of {row}. Wrote picture.png")


def main(names):
    names.sort(key=lambda name: [int(n) for n in re.findall(r" (\d+)\b", os.path.basename(name))])
    print("1. THE REPEATS")
    whole = [read_colours(name) for name in names]
    videos = [remove_repeats(colours, os.path.basename(name))
              for colours, name in zip(whole, names)]
    print(f"\n2. THE ROW LENGTH, from {sum(map(len, videos)):,} pixels")
    row = compare_lengths(videos, "repeats left out")
    compare_lengths(whole, "CONTROL, repeats left in")
    random = np.random.default_rng(1)
    compare_lengths([random.permutation(video) for video in videos], "CONTROL, random order")
    if len(videos) > 2:
        videos = best_order(videos, row)
    write_picture(np.concatenate(videos), row)


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(print(__doc__))
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r}. Without arguments the program prints help.")
    main(sys.argv[1:])
