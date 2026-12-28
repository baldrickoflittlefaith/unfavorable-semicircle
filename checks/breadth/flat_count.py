"""Counts the list that the two videos of BREADTH hold, and tests whether it fills a flat picture
with rows of 1,376 pixels. Written to be read.

    python3 flat_count.py "BREADTH 0-....webm" "BREADTH 1-....webm"

THE BACKGROUND. Every frame of BREADTH is one color, an entry of a long list. 90 frames cover 102
entries, so 12 of 102 are not shown. The entries draw rings of 96 corners, one after the other. A
second picture lies in the hues at the start of the list, in rows of 1,376 entries
(breadth_hues.py shows this).

THE QUESTION. Was the whole list laid out as a picture of that width? Then its length should be a
whole number of such rows.

THE TEST
  1. Where does a ring begin? From one ring to the next the color jumps. The program takes the mean
     step of the color at each of the 96 possible places, for each video apart. The first 300,000
     frames are left out because of the second picture. CONTROL: the 95 other places.
  2. The entries of both videos are counted from the first whole ring on. How many rings and how
     many rows of 1,376 is that?

GIVEN. That no whole ring is missing between the two videos. The second begins inside the ring
in which the first ends, and the parts of this ring overlap by two entries.

EXPECTED. A ring begins at place 6 in BREADTH 0 and at place 54 in BREADTH 1, with steps of 21 and
13 levels; all other places 7 and 5 at most. The whole list has 1,787,424 entries, which are 18,619
rings and exactly 1,299 rows.

LIMIT. A whole number of rings is a whole number of rows of 1,376 by chance once in 43 times, so
the count alone proves nothing. Together with the width of the second picture it makes the flat
layout very likely. Below the second picture the colors of an entry are no more like those of the
one 1,376 later than of others, because there the list draws rings and no picture.

Needs Python 3, numpy, ffmpeg, and video_steps.py in the same folder.
"""
import math
import sys

import numpy as np

from video_steps import check_files, colours

RING = 96
WIDTH = 1376
LATER = 300000


def entry(frame):
    """The place in the list of its video that a frame shows."""
    return (102 * frame + 414) // 90


def find_the_ring(video, name):
    """The place in the list, from 0 to 95, at which rings begin."""
    points = colours(video)
    entries = entry(np.arange(len(points)))
    steps = np.abs(np.diff(points, axis=0)).max(axis=1)
    usable = np.diff(entries) == 1
    usable[:LATER] = False
    mean = np.array([steps[usable & (entries[1:] % RING == place)].mean()
                     for place in range(RING)])
    begin = int(mean.argmax())
    print(f"   {name}: {len(points):,} frames, entries {entries[0]} to {entries[-1]:,}. A ring "
          f"begins at place {begin} of {RING}")
    print(f"      step there {mean[begin]:.1f} levels; CONTROL, the other places "
          f"{np.median(mean):.1f} in the middle case, {np.sort(mean)[-2]:.1f} at most")
    return begin, int(entries[0]), int(entries[-1])


def main(first, second):
    print("1. THE RINGS")
    begin, _, last = find_the_ring(first, "BREADTH 0")
    later_begin, later_first, later_last = find_the_ring(second, "BREADTH 1")
    in_first = last - begin + 1
    before_ring = (later_begin - later_first) % RING
    over = in_first % RING + before_ring
    twice = over % RING
    total = in_first + (later_last - later_first + 1) - twice
    print("\n2. THE COUNT, from the first whole ring on")
    print(f"   BREADTH 0 ends with {in_first % RING} corners of a ring; BREADTH 1 begins with the "
          f"last {before_ring} of one")
    print(f"   Together {over}, for a ring of {RING}: {twice} are sent twice")
    print(f"   whole list: {total:,} entries = {total / RING:,.2f} rings = "
          f"{total / WIDTH:,.2f} rows of {WIDTH:,}")
    print("   A whole number of rings is a whole number of such rows once in "
          f"{WIDTH // math.gcd(WIDTH, RING)} times")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    check_files(sys.argv[1:])
    main(*sys.argv[1:])
