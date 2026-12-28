"""Shows that the series DEPTH posted a part of its numbers twice. Written to be read.

    python3 depth_again.py july.html december.html DEPTH_composite.png

WHAT IT SHOWS. DEPTH, a series of numbered clips on Twitter, stopped in July 2016 at number 28512
and went on in November. It did not go on with 28513, but began again at about 28154, so that 359
numbers were posted a second time.

HOW. Twitter states on the front page of an account how many tweets it has posted. Two saved copies
of that page, of July 27 and December 8, 2016, give two counts. Their difference is the number of
clips posted between them. The picture of the community has four points for each clip that was saved
and shows which numbers were posted at all.

GIVEN. That nothing else was posted in between; the newest tweets on both pages are clips of DEPTH.
Deleted tweets would lower the count.

CONTROL. The number of clips if DEPTH had gone on with 28513.

THE FILES. The pages are those of the Wayback Machine:
    https://web.archive.org/web/20160727083425/https://twitter.com/unfavorablesemi
    https://web.archive.org/web/20161208221434/https://twitter.com/unfavorablesemi
DEPTH_composite.png is tomasfra's picture from tomasf.se, 30,001 clips in the order of the numbers.

EXPECTED. The count rose by 1,845. From 28154 to 30000 the picture has 1,844 clips, and from 28513
only 1,485. Which number was the first of the second part is a conclusion from this count, so it
may be off by one or two.

Needs Python 3, numpy and Pillow.
"""
import html
import os
import re
import sys

import numpy as np
from PIL import Image

STOPPED, LAST = 28512, 30000


def read_page(name):
    """The count of tweets, and the number of the newest clip of DEPTH on the page."""
    with open(name, encoding="utf-8", errors="replace") as file:
        page = html.unescape(file.read())
    count = re.search(r'"?statuses_count"?:(\d+)', page)
    if not count:
        sys.exit(f"{name!r} is not a saved front page of a Twitter account.")
    clips = [int(number) for number in re.findall(r"DEPTH (\d+)", page)]
    return int(count[1]), clips


def main(july, december, picture):
    before, clips_before = read_page(july)
    after, clips_after = read_page(december)
    print(f"July 27, 2016:     {before:,} tweets; clips of DEPTH on the page up to "
          f"{max(clips_before)}")
    print(f"December 8, 2016:  {after:,} tweets; clips of DEPTH on the page up to "
          f"{max(clips_after)}")
    rise = after - before
    print(f"posted in between: {rise:,}")

    # Four pixels side by side belong to one clip. A missing clip is transparent
    pixels = np.asarray(Image.open(picture).convert("RGBA")).reshape(-1, 4, 4)[:LAST + 1]
    there = (pixels[:, :, 3] > 0).all(axis=1)
    print(f"\nclips in the picture: {there.sum():,} of the numbers 0 to {LAST}")
    print(f"CONTROL, from {STOPPED + 1} to {LAST}: {there[STOPPED + 1:].sum():,} clips, "
          f"{rise - there[STOPPED + 1:].sum()} too few")
    from_there = there[::-1].cumsum()[::-1]               # clips from each number to the last
    first = np.flatnonzero(from_there >= rise)[-1]
    print(f"{rise:,} clips up to {LAST} begin at number {first}")
    print(f"from 28154 to {LAST}: {from_there[28154]:,} clips")


if __name__ == "__main__":
    if len(sys.argv) != 4 or not all(os.path.isfile(name) for name in sys.argv[1:]):
        sys.exit(__doc__)
    main(*sys.argv[1:])
