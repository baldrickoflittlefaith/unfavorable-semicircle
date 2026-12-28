"""Shows that the picture in the video PER is filled one square at a time. Written to be read.

    python3 per_squares.py            downloads PER (0.2 MB)
    python3 per_squares.py FILE       uses another copy of PER

WHAT IT SHOWS. The picture of 16 x 16 pixels starts white and is filled with colour from the top
down, again and again. It consists of 4 x 4 squares, which change in reading order: left to right,
then the next row.

HOW. 1. The length of the loop is the distance in frames at which the video is most like itself. 2.
The loops are averaged. For each square the frame is noted at which its colour changes most.
Squares that change by less than 20 of 255 are left out. The jump back to white, in the last frames
of a loop, is left out too.
3. If the squares change in reading order at a steady pace, these frames lie on a straight line.

CONTROL. The 16 squares in 10,000 random orders: how often is the line fitted as well?

This was first published by mnat on 25 December 2026 (github.com/MaheshNat/unfavorable-semicircle).
The program was written for this wiki. Needs Python 3, numpy and ffmpeg.

EXPECTED. A loop of 46 frames. The squares follow each other by 2.9 frames, with a spread of about
1. None of the 10,000 random orders does as well.
"""
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
import zlib

import numpy as np

ARCHIVE = ("https://archive.org/download/unfavorable-semicircle-archive/"
           "Unfavorable%20Semicircle%20Archive.rar/")
FIRST_CHANNEL = "Unfavorable Semicircle Archive/First Youtube/"
PER = ("", "\u2650PER.mp4", "6e9eb063")


def fetch(folder, name, checksum):
    """
    Download one video, unless it is here already, and compare its checksum with the archive's.
    """
    if not os.path.exists(name):
        address = ARCHIVE + urllib.parse.quote(FIRST_CHANNEL + folder + name, safe="")
        print("downloading", name, flush=True)
        try:
            urllib.request.urlretrieve(address, name + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\nThe video is at {address}\n"
                     f"It can also be saved in this folder under the name {name}")
        os.rename(name + ".part", name)
    with open(name, "rb") as file:
        if f"{zlib.crc32(file.read()):08x}" != checksum:
            sys.exit(f"{name} is not the file expected. Delete it and try again.")
    return name


def read_frames(video, size):
    """All frames as numbers: frame, row, column, and red, green or blue."""
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0",
                          "-fps_mode",
                          "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, size, size, 3)


def find_loop(squares):
    """The distance, in frames, at which the video differs least from itself."""
    distances = np.arange(10, 100)
    apart = [np.abs(squares[d:] - squares[:-d]).mean() for d in distances]
    return int(distances[np.argmin(apart)]), min(apart), float(np.median(apart))


def spread_from_line(order, moments):
    line = np.polyfit(order, moments, 1)
    return np.std(moments - np.polyval(line, order)), line[0]


def main(arguments):
    if len(arguments) > 1 or "-h" in arguments or "--help" in arguments:
        sys.exit(print(__doc__))
    if arguments and not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program with -h for help.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    frames = read_frames(arguments[0] if arguments else fetch(*PER), 16).astype(float)
    # The average colour of each of the 4 x 4 squares, numbered from 0 to 15 in reading order
    squares = frames.reshape(-1, 4, 4, 4, 4, 3).mean(axis=(2, 4)).reshape(-1, 16, 3)
    loop, apart, usual = find_loop(squares)
    print(f"{len(squares)} frames. The picture repeats after {loop} frames: difference "
          f"{apart:.1f} of 255 "
          f"there, {usual:.1f} at the middle distance")

    # The loops begin where the whole picture jumps back to white. The first, which starts slower,
    # is left out
    brightness = squares.mean(axis=(1, 2))
    jump = loop + int(np.argmax(np.diff(brightness[loop:2 * loop + 1]))) + 1
    starts = range(jump, len(squares) - loop + 1, loop)
    average = np.mean([squares[start:start + loop] for start in starts], axis=0)
    change = np.abs(np.diff(average, axis=0)).max(axis=2)[:loop - 3]
    moments, size = change.argmax(axis=0) + 1, change.max(axis=0)
    clear = size > 20
    print(f"\nthe frame of the largest change of each square, in the average of {len(starts)} "
          "loops "
          "(- is unclear):")
    for row in range(4):
        print("   " + " ".join(f"{moments[i]:3}" if clear[i] else "  -"
                               for i in range(4 * row, 4 * row + 4)))

    order = np.arange(16)
    spread, pace = spread_from_line(order[clear], moments[clear])
    chance = np.random.default_rng(1)
    as_good = sum(spread_from_line(chance.permutation(16)[clear], moments[clear])[0] <= spread
                  for _ in range(10000))
    print(f"\nfrom square to square {pace:.2f} frames, with a spread of {spread:.1f} frames, in "
          f"{clear.sum()} squares")
    print(f"CONTROL, random orders of the squares that do as well: {as_good:,} of 10,000")
    print("\nIf no random order does as well, the squares are filled in reading order, one at a "
          "time.")

if __name__ == "__main__":
    main(sys.argv[1:])
