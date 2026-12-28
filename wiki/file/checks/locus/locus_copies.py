"""Shows that LOCUS sends one piece eight times, turned and mirrored. Written to be read.

    python3 locus_copies.py "LOCUS 0.webm" "LOCUS 2.webm" "LOCUS 4.webm" ...

The first video is the original. Each further one is compared with it. The videos with even
numbers, 0 to 14, hold the first half of the eight copies, those with odd numbers the second half.

WHAT IT SHOWS. Every frame has one color, taken as a place: red is across, green is up, blue is
depth. Six frames give one small square, as two triangles with
the corners 1, 2, 3 and 3, 4, 1. The first frame of a video stands alone. About one frame in 60 is
black by an error; squares with such a frame are left out. If a second video sends the same squares in
the same order, only turned, mirrored and moved, then ONE such movement carries every square of the
second list onto the square with the same number in the first.

HOW. The middle of each square is the average of its six frames. That movement is calculated which
brings the two lists closest together, by least squares (Kabsch's method). It may turn, mirror and
shift, but not stretch or bend. What remains is the distance between squares of the same number.

GIVEN. That six frames make a square, and nothing about the movement.

CONTROL. The same with the second list one square later, and in random order. If only the general
form of the two shapes were alike, this would change little.

EXPECTED. In place, squares lie about 1.2 levels apart in each color, of 255, and in random order
28. One square later it is 1.8, more than in place although neighboring squares touch. A mirrored
copy is one whose movement turns left into right.

Needs Python 3, numpy and ffmpeg. The videos are fetched with get_files.py and files.tsv; each has
about 130 MB.
"""
import os
import shutil
import subprocess
import sys

import numpy as np


def read_squares(video):
    """The middle of every square, as three numbers. It is empty (NaN) if a frame is black."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0", "-fps_mode",
               "passthrough", "-vf", "scale=1:1:flags=area", "-pix_fmt", "rgb24", "-f",
               "rawvideo", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read the pictures of {video!r}.")
    colours = np.frombuffer(result.stdout, np.uint8).reshape(-1, 3).astype(float)[1:]
    colours[colours.sum(axis=1) < 60] = np.nan                       # a black frame
    six = colours[:len(colours) // 6 * 6].reshape(-1, 6, 3)
    return six.mean(axis=1)


def carry(one, other):
    """The movement that brings `other` closest to `one`: what remains in each color, and whether
    the movement is a mirror."""
    whole = np.isfinite(one[:, 0]) & np.isfinite(other[:, 0])
    one, other = one[whole], other[whole]
    middle_one, middle_other = one.mean(axis=0), other.mean(axis=0)
    left, _, right = np.linalg.svd((other - middle_other).T @ (one - middle_one))
    movement = left @ right                                          # turns, and may mirror
    remains = (other - middle_other) @ movement + middle_one - one
    return np.sqrt((remains ** 2).mean()), np.linalg.det(movement) < 0


def main(videos):
    first = read_squares(videos[0])
    print(f"{os.path.basename(videos[0])}: {len(first):,} squares")
    random = np.random.default_rng(1)
    for video in videos[1:]:
        second = read_squares(video)
        count = min(len(first), len(second)) - 1
        one = first[:count]
        remains, mirrored = carry(one, second[:count])
        later, _ = carry(one, second[1:count + 1])
        shuffled, _ = carry(one, random.permutation(second[:count]))
        print(f"{os.path.basename(video)}: {len(second):,} squares, "
              f"{'mirrored' if mirrored else 'turned, not mirrored'}. In place they lie "
              f"{remains:.2f} levels apart")
        print(f"   CONTROL, one square later {later:.2f}; in random order {shuffled:.2f}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r} in this folder.")
    main(sys.argv[1:])
