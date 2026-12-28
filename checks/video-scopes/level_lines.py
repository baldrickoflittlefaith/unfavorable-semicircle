"""Shows why the video scope of NEO consists of level lines. Written to be read.

    python3 level_lines.py ♐NEO.mp4 ♐CFO.mp4

BACKGROUND. A video scope marks for every pixel how bright it is. NEO is a book: each frame is one
letter, whose number is split into two halves from 0 to 15, one shown as red and one as green.

WHAT IT SHOWS. The red and the green of NEO take 16 values only, the multiples of 16. Each of them
is one line in the scope.

HOW. Each frame becomes one color. For red, green and blue the program counts how many frames lie
within 3 levels of a multiple of 16, and names the most frequent multiples. The two ends, 0 and
256, are left out of the first count, because the colors of any picture that are too dark or too
bright gather there.

GIVEN. The distance of 16.

CONTROLS. Values without such a rule are within 3 levels of a multiple in 7 of 16 cases, 44%. CFO
is an ordinary picture of the same channel.

EXPECTED. NEO: red and green nearly always on a multiple, red mostly on 6 and 7, which begin the
numbers of all small letters, and then on 2, that of the space. CFO: about 44%.

WHAT IT DOES NOT SHOW. What the text says; read_text.py on the page of the hidden texts reads it.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import os
import sys

import numpy as np

from video_steps import check_files, colours

NEAR = 3


def main(video):
    values = colours(video)
    print(f"{os.path.basename(video)}: {len(values):,} frames")
    for name, column in zip(("red", "green", "blue"), values.T):
        if column.mean() < 5:
            print(f"   {name:5} is not used (mean {column.mean():.1f})")
            continue
        step = np.rint(column / 16).astype(int)
        inner = (column > 8) & (column < 248)
        close = (np.abs(column - 16 * step) <= NEAR)[inner].mean()
        share = np.bincount(step, minlength=17) / len(step)
        most = ", ".join(f"{k} ({share[k]:.0%})" for k in np.argsort(-share)[:4])
        print(f"   {name:5} within {NEAR} levels of a multiple of 16: {close:.1%}; most frequent "
              f"multiples: {most}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    for file_name in sys.argv[1:]:
        main(file_name)
