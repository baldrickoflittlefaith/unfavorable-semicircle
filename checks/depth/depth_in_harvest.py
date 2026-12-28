"""Shows that the picture of DEPTH is the top of the picture of HARVEST.

    python3 depth_in_harvest.py HARVEST.webm DEPTH_composite.png

HOW. HARVEST shows one pixel of a picture in each frame, and every 15th frame repeats the one
before. The program takes the first 172 rows from the video, leaves the repeats out, and
compares them, pixel by pixel, with the picture that Tomas F made from the clips of DEPTH on
Twitter. A pixel agrees if red, green and blue are all within 12 levels of 255.

CONTROL. The picture of DEPTH moved to 200 wrong places in the same 172 rows. Black pixels agree by
chance in many places, so in the control only those that are not black in DEPTH are counted.

NEEDED. Python 3, numpy, Pillow, ffmpeg and two files. Nothing is downloaded here.
  HARVEST.webm          389 MB, from the Internet Archive. Its first quarter is read
  DEPTH_composite.png   tomasf.se/projects/semi/DEPTH_composite.png, 700 x 172 pixels, empty where
                        a clip was not found

EXPECTED. 118,986 of 118,988 pixels agree, and the two others differ by 13 levels. In wrong
places at most 8.3% of the pixels that are not black agree.
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

WIDTH, ROWS = 700, 172
GROUP = 15                                     # one frame in so many is a repeat
NEAR = 12                                      # levels of 255
BLACK = 40


def read_colours(video, frames):
    """One color for each frame. The median of the frame ignores its stray dots."""
    size = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=width,height", "-of", "csv=p=0", video],
                          stdout=subprocess.PIPE, check=True, text=True).stdout
    width, height = (int(number) for number in size.strip().split(",")[:2])
    process = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-i", video,
                                "-frames:v", str(frames), "-fps_mode", "passthrough",
                                "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
                               stdout=subprocess.PIPE)
    colours = np.zeros((frames, 3), np.int16)
    for k in range(frames):                    # one frame at a time, to save memory
        frame = process.stdout.read(width * height * 3)
        if len(frame) < width * height * 3:
            sys.exit(f"The video has only {k} frames, and {frames} are needed. Is it HARVEST?")
        colours[k] = np.median(np.frombuffer(frame, np.uint8).reshape(-1, 3), axis=0)
    return colours


def leave_out_repeats(colours):
    """The place in every 15 at which the color changes least is the repeat."""
    change = np.abs(np.diff(colours, axis=0)).mean(axis=1)
    places = np.arange(1, len(colours)) % GROUP
    changes = [change[places == place].mean() for place in range(GROUP)]
    repeat = int(np.argmin(changes))
    print(f"every {GROUP}th frame of HARVEST, number {repeat} of the group, changes the color by "
          f"{changes[repeat]:.2f} levels, the others by {np.median(changes):.1f}")
    return colours[np.arange(len(colours)) % GROUP != repeat]


def share_that_agrees(harvest, depth, counted):
    return (np.abs(harvest - depth).max(axis=2) <= NEAR)[counted].mean()


def main(video, composite):
    colours = leave_out_repeats(read_colours(video, WIDTH * ROWS * GROUP // (GROUP - 1)))
    harvest = colours.reshape(ROWS, WIDTH, 3)
    picture = np.asarray(Image.open(composite).convert("RGBA")).astype(np.int16)
    if picture.shape[:2] != (ROWS, WIDTH):
        sys.exit(f"{composite!r} is not {WIDTH} x {ROWS} pixels")
    depth, known = picture[..., :3], picture[..., 3] > 0
    differences = np.abs(harvest - depth).max(axis=2)[known]
    print(f"in place: {(differences <= NEAR).sum():,} of the {known.sum():,} known pixels agree. "
          f"The largest difference is {differences.max()} levels")
    bright = known & (depth.max(axis=2) > BLACK)
    random = np.random.default_rng(1)
    shares = []
    for _ in range(200):
        moves = (int(random.integers(3, ROWS - 3)), int(random.integers(0, WIDTH)))
        shares.append(share_that_agrees(np.roll(harvest, moves, axis=(0, 1)), depth, bright))
    print(f"CONTROL, 200 wrong places: of the {bright.sum():,} pixels that are not black at most "
          f"{max(shares):.1%} agree, typically {np.median(shares):.1%}")
    print(f"   in place, the same pixels: {share_that_agrees(harvest, depth, bright):.1%}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(print(__doc__))
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r}. Without arguments the program prints help.")
    main(*sys.argv[1:])
