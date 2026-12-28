"""Were the missing clips of NIL and DEPTH online? Twitter's own count decides. Continues
count_tweets.py, which does the same for the end of MUL.

    python3 count_tweets_later.py 20160411083711_unfavorablesemi.html \\
                                  20160606084210_unfavorablesemi.html \\
                                  20160727083425_unfavorablesemi.html nil.txt DEPTH_composite.png

WHAT IT SHOWS. Three saved profile pages, of April 11, June 6 and July 27, 2016, each name the number
of tweets that the account had. A clip that was online is counted, even if nobody saved it. The
RISE between two pages, less the clips KNOWN from the time between, is the most that can have been
online unseen. All other missing clips were not online when the page was saved.

HOW. 1. The program reads from each page the count and the newest clip that it shows. 2. Known clips
of NIL are the characters in nil.txt; "-" stands for a missing one. The series ends with number
30662, which is no letter. 3. Known clips of DEPTH are the coloured pixels of the community's
picture. Each clip gave four pixels side by side, and a clip that nobody saved left them
transparent. The numbers run along the rows. 4. Three
further tweets of the summer are known by name: NIL 30662, 658427 and 574016, and one clip of
DEPTH, 28153, was posted twice.

COMPARISON. Had all missing clips been online, the number would equal the count of the missing.

EXPECTED. NIL from 1413 to 30661: 637 numbers are missing, and at most 62 were online, so at least
90% were not. DEPTH from 0 to 28512: 251 are missing, and at most 47 were online, so at least 81%
were not. The count cannot tell a failed post from a clip that was deleted before the page was
saved.

Needs Python 3, numpy and Pillow. The five files are linked
on the wiki's page "Twitter".
"""
import os
import re
import sys

import numpy as np
from PIL import Image

LAST_NIL = 30661                       # the last clip of NIL with a letter
LAST_DEPTH = 28512                     # the last number before the pause of summer 2016
NAMED = ("NIL 30662", "658427", "574016", "DEPTH 28153, posted again")


def read_page(name):
    """The count of tweets, and the newest clip on the page as (series, number)."""
    with open(name, encoding="utf-8", errors="replace") as file:
        page = file.read()
    count = int(re.search(r"statuses_count&quot;:(\d+)", page)[1])
    series, number = re.search(r"(MUL|NIL|DEPTH) (\d+)", page).groups()
    print(f"{os.path.basename(name)}: {count:,} tweets; the newest clip is {series} {number}")
    return count, int(number)


def judge(series, rise, known, missing):
    unseen = rise - known
    print(f"{series}: the count rose by {rise:,}; known clips {known:,}. At most {unseen} of the "
          f"{missing} missing clips were online, so at least {1 - unseen / missing:.0%} were not.")
    print(f"   COMPARISON: had all been online, the count would have risen by {known + missing:,}")


def main(april, june, july, nil_list, depth_picture):
    count_april, last_in_april = read_page(april)
    count_june, _ = read_page(june)
    count_july, _ = read_page(july)

    with open(nil_list, encoding="utf-8") as file:
        letters = "".join(file.read().split())[last_in_april + 1:LAST_NIL + 1]
    known = sum(letter != "-" for letter in letters)
    judge("NIL", count_june - count_april, known, len(letters) - known)

    pixels = np.asarray(Image.open(depth_picture).convert("RGBA")).reshape(-1, 4, 4)
    saved = (pixels[:, :, 3] > 0).any(axis=1)[:LAST_DEPTH + 1]          # four pixels a clip
    known = int(saved.sum())
    judge("DEPTH", count_july - count_june, known + len(NAMED), len(saved) - known)


if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    for file_name in sys.argv[1:]:
        if not os.path.isfile(file_name):
            sys.exit(f"There is no file {file_name!r} in this folder.")
    main(*sys.argv[1:])
