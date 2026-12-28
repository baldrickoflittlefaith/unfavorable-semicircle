"""Tests whether the number of gaps that season_gaps.py finds can be used as the number of missing
videos. Written to be read.

    python3 gap_counts.py videos.csv

THE QUESTION. season_gaps.py leaves places empty where a video seems to be missing. For seasons 4,
5, 6 and 10 this gives a number of missing videos. Is it a measurement?

THE TEST. The same season is cut into pieces of 20 to 60 videos, which are put in random order. No
picture is left. If the season's own order is that of a picture with gaps, it should need FEWER
gaps than such copies, because its rows fit once the true gaps are left. If it needs as many or
more, the number says nothing about missing videos.

CONTROL. Season 17, where other tests show a picture. There the true order should need fewer.

EXPECTED. Season 4 needs 868 gaps, 5 needs 874 and 10 needs 523, and all five copies of each need
fewer. Season 6 needs 331, among its copies (288 to 493). THE CONTROL IS MISSED: season 17 needs
430, and two of its five copies need fewer (287 and 330). With this program the number of gaps is
therefore no measurement for any season, not even for one with a picture. An earlier program of
this wiki, with other settings, found 665 for season 17 and at least 1,169 for its copies.

GIVEN. The width of 100 videos to a row, the middle 1,800 videos of each season, and the settings
of season_gaps.py. The result holds for this program. A better one may still find the gaps.

Needs Python 3, numpy, and season_gaps.py in the same folder. Takes about 12 minutes.
"""
import os
import sys

import numpy as np

from season_gaps import MIDDLE, in_pieces, line_up, read_season

WIDTH = 100
COPIES = 5


def gaps(name, colours):
    places = line_up(name, colours, WIDTH)[0]
    return places[-1] + 1 - len(places)


def main(table):
    print("empty places left among the middle 1,800 videos, 100 to a row")
    print("season   as posted   five copies in random pieces        copies with fewer")
    for name in ("4", "5", "6", "10", "17"):
        colours = read_season(table, name)
        start = max(0, (len(colours) - MIDDLE) // 2)
        part = colours[start:start + MIDDLE]
        chance, real = np.random.default_rng(1), gaps(name, part)
        copies = [gaps(name, in_pieces(part, WIDTH, chance)) for _ in range(COPIES)]
        print(f"{name:>6}   {real:9,}   {' '.join(f'{count:5,}' for count in copies)}"
              f"            {sum(count < real for count in copies)} of {COPIES}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r} here. videos.csv is on this wiki.")
    main(sys.argv[1])
