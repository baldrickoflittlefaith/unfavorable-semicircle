"""Counts how much of BRINE's sound comes from each of two Windows program files. Written to be
read.

    python3 brine_shares.py Qt5WebKit.dll libcef.dll "BRINE 0-cSHu0M0jJRI.webm" ...

with any of the 16 videos of BRINE, 0 to 15, under their names in the archive.

WHAT IT SHOWS. brine_libraries.py finds the two files in two videos, BRINE 4 and 6. This program
listens to all 16, every 20 seconds from 0:05 on, at nine moments in each. It says which file is
played at each moment and counts them. It uses the steps of brine_libraries.py, which also says
where the two files are lawfully found. They are read as numbers and never run.

HOW. At each moment two short pieces are read, one 6,000 bytes after the other, and each is laid on
every place of both files. A file counts as played if the two best places are 6,000 bytes apart,
give or take two. Pieces that fit by chance would lie anywhere.

GIVEN. 5,000 bytes a second, and that a second recording lies over the file and is subtracted.

CONTROL. The same pieces read backwards.

WHAT IT CANNOT SHOW. A moment at which the sound changes from one place to another, or at which the
file holds long runs of equal numbers, is counted as "neither". 144 moments give each share to
within about 7 percentage points. The page has the shares measured without gaps.

EXPECTED. Qt5WebKit.dll at 33 of 144 moments (23%) and libcef.dll at 110 (76%), neither at one,
in BRINE 12 at 1:45. Backwards none. The run takes half an hour on a busy computer.
Needs Python 3, numpy, ffmpeg, and brine_libraries.py in the same folder.
"""
import os
import re
import sys

import numpy as np

from brine_libraries import APART, VALUES_A_SECOND, file_to_numbers, read_piece, recognise
from brine_libraries import remove_slow_changes, search

MOMENTS = range(5, 176, 20)
AT_ONCE = 32                      # pieces sought together, so that the memory stays small


def places_of(pieces, file_numbers):
    """The best place of each piece in the file."""
    found = []
    for first in range(0, len(pieces), AT_ONCE):
        found += search(pieces[first:first + AT_ONCE], file_numbers)
    return np.array([place for _, place in found])


def main(files, videos):
    videos.sort(key=lambda name: int(re.search(r"BRINE (\d+)", name)[1]))
    names, pieces = [], []
    for video in videos:
        for second in MOMENTS:
            pieces += [read_piece(video, second + part * APART / VALUES_A_SECOND)
                       for part in (0, 1)]
    played = {}
    for file_name in files:
        data, (public_name, _, _) = recognise(file_name)
        names.append(public_name.split(" ")[0])
        numbers = remove_slow_changes(file_to_numbers(np.frombuffer(data, np.uint8)))
        forwards = places_of(pieces, numbers)
        backwards = places_of([piece[::-1] for piece in pieces], numbers)
        played[names[-1]] = np.abs(forwards[1::2] - forwards[::2] - APART) <= 2
        wrong = np.abs(backwards[::2] - backwards[1::2] - APART) <= 2
        print(f"CONTROL, {names[-1]} backwards: at {wrong.sum()} of {len(wrong)} moments", flush=True)
    print("\nEvery 20 seconds: Q for Qt5WebKit.dll, c for libcef.dll, - for neither")
    signs = np.where(played["Qt5WebKit.dll"], "Q", np.where(played["libcef.dll"], "c", "-"))
    for number, video in enumerate(videos):
        row = signs[number * len(MOMENTS):(number + 1) * len(MOMENTS)]
        print(f"   {re.search(r'BRINE [0-9]+', video)[0]:9} {' '.join(row)}")
    for name, sign in (("Qt5WebKit.dll", "Q"), ("libcef.dll", "c"), ("neither", "-")):
        count = (signs == sign).sum()
        print(f"{name:14} {count:4} of {len(signs)} moments, {count / len(signs):.0%}")


if __name__ == "__main__":
    dlls = [name for name in sys.argv[1:] if name.endswith(".dll")]
    films = [name for name in sys.argv[1:] if not name.endswith(".dll")]
    if len(dlls) != 2 or not films:
        sys.exit(__doc__)
    for needed in dlls + films:
        if not os.path.isfile(needed):
            sys.exit(f"There is no file {needed!r} in this folder.")
    main(dlls, films)
