"""Tests whether the pixels of LOCK that no video shows belong to the original picture. Written to
be read.

    python3 lock_quarter_turn.py ♐LOCK.mkv june_22_LOCK_version.png OUR-FAKE-lock-better-not-original.png

BACKGROUND. Each frame of LOCK is one pixel of a picture of 250 x 250. The picture was made at 38
pixels a second and saved at 30 frames a second, so that about one pixel in five is in no frame. In
June 2022 a Twitter account posted a copy with all 62,500 pixels. The third file is a forgery made
by this project from the video alone. Two lines of words are written across it, so that nobody
takes it for an original; the places under them are left out here.

WHAT IT SHOWS. If LOCK is turned by 90 degrees, its colors resemble the unturned ones slightly. The
pixels that the video lacks have the same property in the copy of 2022, and not in the forgery.

HOW. 1. Each frame becomes one color. Frame number k shows pixel (38 x k + start) / 30, without the
fraction. The start from 0 to 23 is taken at which frames and copy agree best. The pixels that no
frame shows are the unseen ones. 2. From each pixel green is taken from red, and blue from green,
and then the mean of the 24 pixels around it is taken away. 3. The result is compared with itself,
turned by 90 degrees, at all places where at least one of the two pixels is unseen. The likeness
(correlation) is 1 for the same picture and 0 for unrelated ones.

GIVEN. The size, the two speeds, and that a quarter turn is to be tried.

CONTROLS. The turned picture moved by up to 10 pixels each way, 440 moves. A half turn. The
forgery.

EXPECTED. 13,158 unseen pixels. Copy of 2022: 0.102 and 0.106, and 0.024 at most when moved.
Forgery: 0.001 and 0.012, no more than when moved.

WHAT IT DOES NOT SHOW. Who posted the copy, who made the video, and why LOCK has this property. The
property is public since December 2026, so a copy published later could have been given it.

Needs Python 3, numpy, Pillow and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np
from PIL import Image

from video_steps import check_files, colours, likeness

SIDE = 250
WORDS = ((55, 71, 50, 200), (181, 197, 50, 200))   # rows and columns with words on the forgery


def read_picture(name):
    """The picture, one point for a pixel. The forgery is stored three times enlarged, beneath a line
    of words that says what it is."""
    picture = np.asarray(Image.open(name).convert("RGB")).astype(float)
    if picture.shape[0] > SIDE:
        picture = picture[-3 * SIDE:, :3 * SIDE][1::3, 1::3]
    return picture


def free_of_words(is_forgery):
    """True at the pixels that can be compared."""
    free = np.ones((SIDE, SIDE), bool)
    for top, bottom, left, right in WORDS if is_forgery else ():
        free[top:bottom, left:right] = False
    return free


def less_surroundings(values):
    """Each value less the mean of the 24 around it."""
    wide = np.pad(values, 2, mode="reflect")
    total = sum(wide[y:y + SIDE, x:x + SIDE] for y in range(5) for x in range(5))
    return values - (total - values) / 24


def compare(values, unseen, free, turns, down=0, right=0):
    """The likeness with the turned picture where at least one of the two pixels is unseen."""
    def turn(each):
        return np.roll(np.rot90(each, turns), (down, right), (0, 1))

    turned = turn(values)
    counted = (unseen | turn(unseen)) & free & turn(free)
    return likeness(values[counted], turned[counted]), counted.sum()


def main(video, copy_name, forgery_name):
    frames = colours(video)
    copy = read_picture(copy_name)
    pixels = copy.reshape(-1, 3)
    number = np.arange(len(frames))
    fits = [likeness(frames, pixels[(38 * number + start) // 30]) for start in range(24)]
    start = int(np.argmax(fits))
    unseen = np.ones(len(pixels), bool)
    unseen[(38 * number + start) // 30] = False
    unseen = unseen.reshape(SIDE, SIDE)
    print(f"{len(frames):,} frames, {len(pixels):,} pixels in the copy. Best start {start}, "
          f"likeness {fits[start]:.4f}")
    print(f"pixels that no frame shows: {unseen.sum():,}")

    moves = [(y, x) for y in range(-10, 11) for x in range(-10, 11) if y or x]
    for title, picture in (("copy of 2022", copy), ("forgery", read_picture(forgery_name))):
        print(title)
        free = free_of_words(title == "forgery")
        for name, first in (("red less green", 0), ("green less blue", 1)):
            values = less_surroundings(picture[..., first] - picture[..., first + 1])
            result, pairs = compare(values, unseen, free, 1)
            highest = max(compare(values, unseen, free, 1, *move)[0] for move in moves)
            half = compare(values, unseen, free, 2)[0]
            print(f"   {name:15} quarter turn {result:+.3f} ({pairs:,} pairs). CONTROLS: highest of "
                  f"{len(moves)} moves {highest:+.3f}, half turn {half:+.3f}")


if __name__ == "__main__":
    check_files(sys.argv[1:4], __doc__, least=3)
    main(*sys.argv[1:4])
