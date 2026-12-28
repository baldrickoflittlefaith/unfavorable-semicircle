"""Shows that BRILL B is one still frame with ten dots, seven of them with a whole ring, and that
its sound is silence. Written to be read.

    python3 brill_b_frame.py "♐BRILL B.mp4" [BRILL-CLIP.mp4 ...]

HOW. 1. Every point is averaged over all frames. The ground is the middle value (median) of all
points. 2. Points that differ from the ground by more than 50 of 255 levels in red, green or blue
are marked. Marked points that touch belong to one dot. 3. A ring: the eight neighbors of a point
have a brightness at least 40 levels from the ground, and it adds up to 255 with that of the
point, to within 15. A bright point then has a dark ring, and a dark point a bright one. 4. The
largest height of the sound is taken on each side.

GIVEN. The limits of 50, 40 and 15 levels.

CONTROLS. The dots are counted with other limits as well. A clip of the BRILL series, if named,
has dots too, but no rings. If more than ten are named, only a table of their dots is printed.

EXPECTED. 50 x 50 points, 1,500 frames, ground 31, 126, 115. Ten dots at every limit from 40 to
70. Seven rings. In the other three dots the edge of the frame cuts the ring. 2,205,696 samples
on each side, all 0. In BRILL 0 no ring, and 8, 8, 8 and 5 dots with limits of 40, 50, 60 and 70:
in the series the dots have shades drawn at random, and those close to the ground are missed. In 301
videos, every 97th of the series, it finds 8, 7, 6 and 5 in the middle case, and never more than 10.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, decode, pictures

SIDE = 50
LIMITS = (40, 50, 60, 70)


def average_frame(video, grey=False):
    """The mean of all frames, and their number."""
    total, count = 0.0, 0
    for frame in pictures(video, SIDE, grey=grey):
        total, count = total + frame.astype(float), count + 1
    return total / count, count


def dots(frame, limit):
    """The marked points in groups that touch, each as a list of (row, column)."""
    ground = np.median(frame.reshape(-1, 3), axis=0)
    left = set(zip(*(k.tolist() for k in np.nonzero(abs(frame - ground).max(axis=2) > limit))))
    groups = []
    while left:
        waiting, group = [left.pop()], []
        while waiting:
            row, column = waiting.pop()
            group.append((row, column))
            near = {(row + i, column + j) for i in (-1, 0, 1) for j in (-1, 0, 1)} & left
            left -= near
            waiting += near
        groups.append(sorted(group))
    return sorted(groups)


def rings(bright):
    """The points whose eight neighbors have the opposite brightness."""
    ground, found = np.median(bright), []
    for row in range(1, SIDE - 1):
        for column in range(1, SIDE - 1):
            around = np.delete(bright[row - 1:row + 2, column - 1:column + 2].ravel(), 4)
            ring, middle = np.median(around), bright[row, column]
            if abs(ring - ground) >= 40 and abs(middle + ring - 255) <= 15:
                found.append((row, column, round(middle), round(ring)))
    return found


def table(videos):
    """The dots and rings of many videos, counted in the same way."""
    counts, ringed = [], 0
    for video in videos:
        frame = average_frame(video)[0]
        counts.append([len(dots(frame, limit)) for limit in LIMITS])
        ringed += bool(rings(average_frame(video, grey=True)[0]))
    print(f"{len(videos)} other videos; {ringed} of them have a ring")
    for limit, found in zip(LIMITS, np.array(counts).T):
        print(f"  limit {limit}: {np.median(found):.0f} dots in the middle case, from {found.min()} "
              f"to {found.max()}; ten in {np.mean(found == 10):.0%} of the videos, more in "
              f"{np.mean(found > 10):.0%}")


def main():
    check_files(sys.argv[1:], __doc__)
    many = len(sys.argv) > 12
    for number, video in enumerate(sys.argv[1:2] if many else sys.argv[1:]):
        frame, count = average_frame(video)
        ground = np.median(frame.reshape(-1, 3), axis=0)
        print(f"{video}: {count:,} frames. Ground: "
              + ", ".join(f"{value:.0f}" for value in ground))
        print("  dots, with limits of 40, 50, 60 and 70 levels:",
              ", ".join(str(len(dots(frame, limit))) for limit in LIMITS))
        found = rings(average_frame(video, grey=True)[0])
        print(f"  whole rings: {len(found)}")
        for row, column, middle, ring in found:
            print(f"    row {row}, column {column}: brightness {middle} in the middle, "
                  f"{ring} around it")
        if number == 0:
            wave = np.frombuffer(decode(video, "-map", "0:a:0", "-f", "f32le"), "<f4")
            wave = wave.reshape(-1, 2)
            print(f"  sound: {len(wave):,} samples on each side, the largest "
                  f"{abs(wave[:, 0]).max():g} and {abs(wave[:, 1]).max():g}")
    if many:
        table(sys.argv[2:])


if __name__ == "__main__":
    main()
