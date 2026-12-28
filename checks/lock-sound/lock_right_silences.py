"""Measures the silences on the right side of LOCK's sound, and the size of a file that would have
them. Written to be read.

    python3 lock_right_silences.py ♐LOCK.mkv

WHY. Computer files were played as sound on the left side of LOCK. The right side sounds like a
file read as GSM, a code for telephone speech. GSM turns every 33 bytes into one block of 160
heights. If a block is not valid, some players hold the block before it. A valid block of one
unchanging height, held in this way, makes a silence that lasts a whole number of blocks.

HOW. The loudness of the movement from one sample to the next is measured for every hundredth of a
second. Silences of 1.4 seconds and more are written down. If the last one is the end of the file,
the blocks before it, at 33 bytes each, give the size of the file.

GIVEN. The length of a block, 11,815.4 of LOCK's 48,000 samples a second, found by earlier tests.
The size depends on it.

CONTROL. The left side, on which two programs play at once, measured in the same way.

EXPECTED. 15 silences: one at the beginning, to 0:01.9, 13 between 4:51 and 25:03, and the last
from 26:30.5 to the end. That is after 6,461 blocks, or 213,200 bytes. The left side
has no silence in this time.

NOT SHOWN. That the silences last whole blocks: their edges are blurred by up to a tenth of a
second, too much for this program. That the player was one that holds blocks, how low the silences
stand, and which file it is (analysis/lock-silences). No file was found.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 48000
BLOCK = 11815.4 / RATE                             # seconds
BYTES_A_BLOCK = 33
HUNDREDTH = RATE // 100
LEAST = 1.4                                        # seconds
QUIET = 0.0002                                     # mean step between samples; full height is 1


def silences(wave):
    """The beginning and end of every silence, in seconds."""
    steps = np.diff(wave)                          # a wave that hardly moves is silent
    whole = len(steps) // HUNDREDTH * HUNDREDTH
    loud = np.sqrt((steps[:whole].reshape(-1, HUNDREDTH) ** 2).mean(axis=1))
    quiet = np.r_[False, loud < QUIET, False]
    edges = np.flatnonzero(np.diff(quiet.astype(int))).reshape(-1, 2)
    return edges[edges[:, 1] - edges[:, 0] >= LEAST * 100] / 100


def main(video):
    found = silences(sound(video, RATE, 1))
    for first, last in found:
        print(f"   {first // 60:3.0f}:{first % 60:05.2f} to {last // 60:3.0f}:{last % 60:05.2f}   "
              f"{(last - first) / BLOCK:7.2f} blocks")
    print(f"{len(found)} silences on the right side")
    print(f"The last silence begins after {found[-1][0] / BLOCK:,.0f} blocks, or "
          f"{found[-1][0] / BLOCK * BYTES_A_BLOCK:,.0f} bytes")
    left = silences(sound(video, RATE, 0))
    inside = [edge for edge in left if 5 < edge[0] and edge[1] < found[-1][0]]
    print(f"CONTROL, the left side in the same time: {len(inside)} silences")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1])
