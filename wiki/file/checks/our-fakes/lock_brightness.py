"""Compares two complete pictures of LOCK with the brightness that the video stores. Written to be
read.

    python3 lock_brightness.py ♐LOCK.mkv june_22_LOCK_version.png OUR-FAKE-lock-better-not-original.png

WHAT IT SHOWS. Every pixel of the copy posted in 2022 that the video shows gives the stored
brightness, to within rounding. So does this project's forgery, but for a few dozen pixels that
miss narrowly. This test therefore cannot tell an original from a careful forgery.

HOW. A video stores brightness as a whole number from 16 to 235. 1. The most frequent stored
brightness of each frame is read, without any conversion. 2. Frame number k shows pixel (38 x k +
11) / 30, without the fraction. 3. The brightness of the picture's color is calculated with its
fraction by the rule of the video (BT.601), and the difference is taken. Rounding alone allows half
a step; 0.508 is allowed here, because the picture was rounded too.

GIVEN. The start of 11 thirtieths; 10 gives the same pixels, and lock_quarter_turn.py finds it by
itself. Two lines of words are written across the published forgery. The places under them are left
out.

CONTROL. The colors of the copy of 2022, each changed at random by up to one level of 255.

EXPECTED. Copy of 2022: none of 49,342 pixels misses. Forgery: 52 of the 45,552 that can be
compared, the largest by 0.510. Without the words it was 61 of all 49,342; that version is not
published. The share of unseen pixels that are lit is 18.5% in the copy and 16.5% in the forgery
(17.8% without the words).

WHAT IT DOES NOT SHOW. Whether the unseen pixels are genuine; lock_quarter_turn.py tests them.

Needs Python 3, numpy, Pillow and ffmpeg, and video_steps.py and lock_quarter_turn.py in the same
folder.
"""
import sys

import numpy as np

from lock_quarter_turn import free_of_words, read_picture
from video_steps import check_files, stored_colours

ALLOWED = 0.508
LIT = 40                                           # brighter than this, on average, is lit


def main(video, copy_name, forgery_name):
    stored = stored_colours(video)[:, 0]
    shown = (38 * np.arange(len(stored)) + 11) // 30

    pictures = [("copy of 2022", read_picture(copy_name).reshape(-1, 3)),
                ("forgery", read_picture(forgery_name).reshape(-1, 3))]
    change = np.random.default_rng(1).integers(-1, 2, pictures[0][1].shape)
    pictures.append(("CONTROL, copy changed by up to 1 level",
                     np.clip(pictures[0][1] + change, 0, 255)))
    print(f"{len(stored):,} frames")
    for title, pixels in pictures:
        free = free_of_words(title == "forgery").ravel()
        bright = 16 + pixels[shown] @ [65.481, 128.553, 24.966] / 255
        miss = np.abs(bright - stored)[free[shown]]
        unseen = np.delete(pixels, shown, axis=0)[np.delete(free, shown)]
        print(f"{title}: {(miss > ALLOWED).sum():,} of {len(miss):,} pixels miss by more than {ALLOWED}, the largest "
              f"by {miss.max():.3f}; {(unseen.mean(axis=1) > LIT).mean():.1%} of the "
              f"{len(unseen):,} unseen pixels are lit")


if __name__ == "__main__":
    check_files(sys.argv[1:4], __doc__, least=3)
    main(*sys.argv[1:4])
