"""Looks for anything in the frames of the video LOCK besides its picture. Written to be read.

    python3 lock_dots.py LOCK.mkv

with the name that the file has.

BACKGROUND. Each frame of LOCK has one plain color, which is one pixel of a picture (lock_picture.py
shows this), and one stray dark dot. The dots could carry a second message: by their number, their
size or their places.

WHAT IS TESTED
  1. Each bright frame is one flat color with one dot. The program counts the points that are at
     least half as dark as black, and then looks for any other point that differs from the color
     of the frame by 4 levels or more, away from the dot.
  2. The places look random. Seven measures are taken of the places of the dots: how evenly they
     are spread over the 2,500 points, the rows and the columns; how evenly the steps from the dot
     of one frame to that of the next are spread, down and across; and how often a dot stands where
     the one 1 to 2,000 frames earlier stood, for the best of these distances and for all together.
     Each measure is compared with 300 sets of places drawn by lot.
  CONTROL. The same with a planted message: one dot in ten is put five points to the right of the
     dot before it. The measures must notice this.

GIVEN. Nothing but the limits above. Frames darker than 40 of 255 are left out, because a dark dot
cannot be found on them.

WHAT IT CANNOT SHOW. That no message exists. Places that were encrypted, or a message in a few of
the dots, would look random too.

EXPECTED. 6,357 bright frames, each with exactly one point that is at least half dark. In 11 of
them another point differs by 4 levels or more, by 14 at most, which the compression of the video
explains. All seven measures of the 9,157 clear dots lie within what the lot gives. The planted
message is noticed in both steps.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, pictures

SIDE = 50
POINTS = SIDE * SIDE
BRIGHT = 60
LIT = 40
FARTHEST = 2000                                        # frames between two dots that are compared
NAMES = ("points", "rows", "columns", "steps down", "steps across", "best distance",
         "all distances")


def unevenness(values, kinds):
    """1 if the values are spread as evenly as by lot, more if some occur too often."""
    counts = np.bincount(values, minlength=kinds)
    expected = len(values) / kinds
    return ((counts - expected) ** 2 / expected).sum() / (kinds - 1)


def measures(frame, place):
    """The seven measures for dots with the numbers of their frames and their places."""
    row, column = place // SIDE, place % SIDE
    next_to = np.flatnonzero(np.diff(frame) == 1)
    down = (row[next_to + 1] - row[next_to]) % SIDE
    across = (column[next_to + 1] - column[next_to]) % SIDE
    by_frame = np.full(frame.max() + 1, -1)
    by_frame[frame] = place
    same = np.zeros(FARTHEST)
    pairs = np.zeros(FARTHEST)
    for distance in range(1, FARTHEST + 1):
        early, late = by_frame[:-distance], by_frame[distance:]
        both = (early >= 0) & (late >= 0)
        same[distance - 1] = (both & (early == late)).sum()
        pairs[distance - 1] = both.sum()
    expected = np.maximum(pairs / POINTS, 1)
    return np.array([unevenness(place, POINTS), unevenness(row, SIDE), unevenness(column, SIDE),
                     unevenness(down, SIDE), unevenness(across, SIDE),
                     ((same - expected) / np.sqrt(expected)).max(), same.sum() / pairs.sum() * POINTS])


def read(video):
    """Of every frame: its brightness, the place of the darkest point, and what else is there."""
    level, place, half_dark, other = [], [], [], []
    rows, columns = np.divmod(np.arange(POINTS), SIDE)
    for picture in pictures(video, SIDE, grey=True):
        points = picture.ravel().astype(int)
        colour = int(np.median(points))
        darker = colour - points
        dot = int(darker.argmax())
        away = np.maximum(abs(rows - dot // SIDE), abs(columns - dot % SIDE)) > 8
        level.append(colour)
        place.append(dot)
        half_dark.append((darker >= colour / 2).sum() if colour else 0)
        other.append(np.abs(darker[away]).max() if darker[dot] > 0 else 0)
    return tuple(np.array(row) for row in (level, place, half_dark, other))


def main(video):
    level, place, half_dark, other = read(video)
    bright = level >= BRIGHT
    print(f"{len(level):,} frames, {bright.sum():,} with a brightness of {BRIGHT} or more")
    print("\n1. WHAT THE BRIGHT FRAMES HOLD")
    counts = np.bincount(half_dark[bright])
    print("   points at least half dark: "
          + ", ".join(f"{k} in {n:,} frames" for k, n in enumerate(counts) if n))
    print(f"   another point that differs by 4 levels or more, over 8 points from the dot: "
          f"{(other[bright] >= 4).sum()} frames, by {other[bright].max()} levels at most")

    clear = np.flatnonzero((level >= LIT) & (half_dark == 1))
    print(f"\n2. THE PLACES OF {len(clear):,} CLEAR DOTS")
    chance = np.random.default_rng(1)
    by_lot = np.array([measures(clear, chance.integers(0, POINTS, len(clear)))
                       for _ in range(300)])
    planted = place[clear].copy()
    marked = np.flatnonzero(chance.random(len(clear) - 1) < 0.1) + 1
    planted[marked] = (planted[marked - 1] // SIDE * SIDE
                       + (planted[marked - 1] % SIDE + 5) % SIDE)
    true, message = measures(clear, place[clear]), measures(clear, planted)
    print("                      LOCK    by lot (lowest, highest of 300)    CONTROL, planted")
    for i, name in enumerate(NAMES):
        low, high = by_lot[:, i].min(), by_lot[:, i].max()
        note = "  noticed" if message[i] > high else ""
        print(f"   {name:15s}{true[i]:8.2f}{low:12.2f}{high:8.2f}{message[i]:26.2f}{note}")
    inside = ((true >= by_lot.min(axis=0)) & (true <= by_lot.max(axis=0))).sum()
    print(f"   {inside} of {len(NAMES)} measures of LOCK lie within what the lot gives")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1])
