"""Shows that the video 574016 is the first row of the picture in JALVINSACH, with one frame in
seven left out.

    python3 first_row.py 574016.mp4 JALVINSACH.webm

HOW. In both videos every frame has one plain color, one pixel of a picture. JALVINSACH, posted 26
days later, has 1,000 pixels to a row, and in the first row 900 of them are colored. 574016 has
773 frames. The program lays them on these 900 pixels in two ways.

TEST 1 leaves out every seventh pixel, or every fifth, sixth, eighth or ninth, from every possible
beginning, and prints the average difference of the colors on the scale of 0 to 255.
TEST 2 is not told any rule. It may leave out any pixels it likes, as long as the order is kept,
and looks for the smallest total difference. It then prints how far apart the left out pixels are.

CONTROLS. Every other distance in test 1; the frames of 574016 backward in test 2.

NEEDED. Python 3, numpy, ffmpeg and the two videos, whose names may differ. JALVINSACH has 84 MB;
only its first 30 seconds are read. Nothing is downloaded here.

EXPECTED. Every seventh pixel from number 15 on: 0.90 levels, by either test. Every other
rule: 55 or more. The frames backward: 45.7, with the left out pixels scattered.
"""
import collections
import os
import subprocess
import sys

import numpy as np

ROW = 900                                                   # coloured pixels in the first row


def read_colours(video, frames):
    """One color for each frame. The median of the frame ignores its stray dots."""
    size = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=width,height", "-of", "csv=p=0", video],
                          stdout=subprocess.PIPE, check=True, text=True).stdout
    width, height = (int(number) for number in size.strip().split(",")[:2])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-frames:v", str(frames),
                          "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE, check=True).stdout
    pictures = np.frombuffer(raw, np.uint8).reshape(-1, width * height, 3)
    return np.median(pictures, axis=1)


def difference(short, long, first, step):
    """Average difference when the pixels first, first + step, ... of the long row are left out."""
    kept = np.ones(len(long), bool)
    kept[first::step] = False
    row = long[kept]
    count = min(len(short), len(row))
    return np.abs(short[:count] - row[:count]).mean()


def try_the_rules(short, long):
    print("1. A FIXED RULE. Average difference of the colors, of 255 levels")
    print(f"   nothing left out: {difference(short, long, len(long), 1):.2f}")
    for step in range(5, 10):
        scores = [difference(short, long, first, step) for first in range(5 * step)]
        first = int(np.argmin(scores))
        print(f"   every {step}th left out, best from number {first}: {scores[first]:.2f}")


def lay_freely(short, long):
    """Each frame of the short row gets one pixel of the long one, in order, with the smallest total
    difference. Returns the average difference and the pixels left out.
    """
    costs = np.abs(short[:, None] - long[None]).mean(axis=2)
    best = np.zeros(len(long) + 1)        # best[k]: total so far, if only k pixels may be used
    taken = []
    for frame in range(len(short)):
        with_this = np.concatenate([[np.inf], best[:-1] + costs[frame]])
        best = np.minimum.accumulate(with_this)
        taken.append(with_this <= best)                    # was the last of the k pixels used?
    used, k = [], len(long)
    for frame in range(len(short) - 1, -1, -1):            # follow the choices back to the start
        while not taken[frame][k]:
            k -= 1
        k -= 1
        used.append(k)
    return best[-1] / len(short), sorted(set(range(max(used) + 1)) - set(used))


def try_freely(short, long):
    print("\n2. ANY PIXELS LEFT OUT")
    for name, row in (("574016", short), ("CONTROL, 574016 backward", short[::-1])):
        average, missing = lay_freely(row, long)
        steps = collections.Counter(np.diff(missing).tolist()).most_common(3)
        print(f"   {name}: difference {average:.2f}, {len(missing)} left out; their distances: " +
              ", ".join(f"{step} ({count} times)" for step, count in steps))


def main(short_video, long_video):
    short = read_colours(short_video, 2000)
    long = read_colours(long_video, ROW)
    print(f"{len(short)} frames, laid on the first {len(long)} pixels of JALVINSACH\n")
    try_the_rules(short, long)
    try_freely(short, long)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(print(__doc__))
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r}. Without arguments the program prints help.")
    main(*sys.argv[1:])
