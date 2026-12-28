"""Counts the different soundtracks of LOCUS. Written to be read.

    python3 distinct_sounds.py "LOCUS 0.webm" "LOCUS 1.webm" ... "LOCUS 15.webm"

HOW. Three pieces of two seconds are taken from each soundtrack, at 1:00, 5:00 and 10:00. Each piece is
laid on the same time of every other soundtrack, up to a second earlier or later, and the best
likeness is noted (correlation; 1 is the same wave, 0 an unrelated one). Two soundtracks count as the
same if the middle one of the three is above 0.8, which leaves room for the losses of compression.

CONTROL. Each piece played backwards.

EXPECTED. Twelve different soundtracks. Same ones above 0.95, different ones and the pieces played
backwards far below 0.8.

Needs Python 3, numpy and ffmpeg, and lock_letters.py and video_steps.py in the same folder.
"""
import os
import sys

import numpy as np

from lock_letters import slide
from video_steps import check_files, sound

RATE = 8000
MOMENTS = (60, 300, 600)                                        # seconds


def likeness(one, two, backwards=False):
    """The middle of the three likenesses. Both sides of the sound are put one after the other."""
    found = []
    for piece, wide in zip(one, two):
        middle = piece[:, RATE:-RATE]
        if backwards:
            middle = middle[:, ::-1]
        found.append(max(slide(middle[side], wide[side]).max() for side in (0, 1)))
    return np.median(found)


def main(names):
    pieces = [[np.stack([sound(name, RATE, side, start=moment - 1, seconds=4).astype(float)
                         for side in (0, 1)]) for moment in MOMENTS] for name in names]
    groups, same, different, control = [], [], [], []
    for number, piece in enumerate(pieces):
        home = None
        for group in groups:
            value = likeness(piece, pieces[group[0]])
            control.append(likeness(piece, pieces[group[0]], backwards=True))
            (same if value > 0.8 else different).append(value)
            if value > 0.8:
                home = group
        if home is None:
            groups.append(home := [])
        home.append(number)
    print(f"{len(names)} videos, {len(groups)} different soundtracks:")
    for group in groups:
        print("   " + " = ".join(os.path.basename(names[number]).split("-")[0] for number in group))
    if same:
        print(f"likeness of the same soundtracks: {min(same):.2f} at least")
    print(f"of different soundtracks: {max(different):.2f} at most")
    print(f"CONTROL, pieces played backwards: {max(control):.2f} at most")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, 2)
    main(sys.argv[1:])
