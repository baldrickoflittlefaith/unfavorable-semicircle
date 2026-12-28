"""Looks for a row length in the video FOLD. Written to be read.

    python3 row_length.py ♐FOLD-C2a46R3xjVQ.webm
    python3 row_length.py ♐CRIMP-Oh5MZWl2S8o.webm

BACKGROUND. In many of these videos each frame is one pixel of a picture, and the pixels follow
row by row. Pixels one row apart lie below each other and are usually alike. The number of frames
to a row can therefore be found by comparing each frame with the one a given distance later.

HOW. The brightness of each frame is compared with that of the frame 5, 6, 7 and so on places
later, up to half of the video. LIKENESS is 1 for equal and about 0 for unrelated rows of numbers.
This is done once with the brightness as it is, and once after the average of the 9 frames around
each frame is taken off, so that slow changes do not count.

CONTROL. Neighbors in FOLD often have the same shade. The runs of equal frames are therefore kept
whole and put into random order, 300 times. If the best likeness of the video is no higher than
that of most random orders, no row length stands out. The second command does the same with CRIMP,
whose rows have 42 pixels.

EXPECTED. FOLD: 0.10 and 0.11 at best, reached by about nine in ten random orders or more. CRIMP:
0.8 at 42, reached by none.
The test does not notice a picture whose rows are unlike each other, or one that lost many frames.

Needs Python 3, numpy, ffmpeg and video_steps.py.
"""
import sys

import numpy as np

from video_steps import check_files, colours

SHORTEST, ORDERS, WINDOW = 5, 300, 9


def scores(bright, longest):
    """Likeness of the frames with those 5 to `longest` places later."""
    found = []
    for distance in range(SHORTEST, longest):
        one, two = bright[:-distance], bright[distance:]
        one, two = one - one.mean(), two - two.mean()
        found.append((one @ two) / np.sqrt((one @ one) * (two @ two)))
    return np.array(found)


def without_slow_changes(bright):
    return bright - np.convolve(bright, np.ones(WINDOW) / WINDOW, "same")


def main(video):
    bright = colours(video).astype(float) @ (0.299, 0.587, 0.114)
    longest = len(bright) // 2
    print(f"{len(bright):,} frames; distances {SHORTEST} to {longest - 1}")
    # Runs of frames that differ by less than 3 of 255 levels stay together
    runs = np.split(bright, np.flatnonzero(np.abs(np.diff(bright)) >= 3) + 1)
    print(f"{len(runs):,} runs of equal frames")
    random = np.random.default_rng(1)
    orders = [np.concatenate([runs[k] for k in random.permutation(len(runs))])
              for _ in range(ORDERS)]
    for title, prepare in (("as it is", lambda row: row),
                           ("without slow changes", without_slow_changes)):
        found = scores(prepare(bright), longest)
        best = np.argsort(-found)[:5]
        print(f"{title}: best " + ", ".join(f"{found[k]:.3f} at {k + SHORTEST}" for k in best))
        chance = np.array([scores(prepare(order), longest).max() for order in orders])
        print(f"   CONTROL, random orders: best {np.median(chance):.3f} in the middle; "
              f"{(chance >= found.max()).mean():.0%} of {ORDERS} reach {found.max():.3f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1])
