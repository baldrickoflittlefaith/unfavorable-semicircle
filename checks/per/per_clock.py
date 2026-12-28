"""Looks for a steady rate of values in the sound of PER, which is too short for value_clock.py.

    python3 per_clock.py PER-Wb0rAQYhVSY.mp4

It takes the steps of value_clock.py, which explains them, with three stretches of 5 seconds in place
of ten of 40. PER lasts 15 seconds.

GIVEN. That a rate near 9,669 is looked for.

CONTROL. The strongest other rhythm within 5% of the rate, in the same stretch, and the agreement of
the three stretches, which are measured apart.

EXPECTED. 9,669.3 in the stretches that hold it.

Needs Python 3, numpy and ffmpeg, and value_clock.py and video_steps.py in the same folder.
"""
import sys

import value_clock
from video_steps import check_files

if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    value_clock.STRETCH, value_clock.STRETCHES = 5, 3
    value_clock.main(sys.argv[1], 9669.3)
