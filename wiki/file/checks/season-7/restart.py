"""Shows that season 7 of the original series is one picture, started twice. Written to be read.

    python3 restart.py videos.csv

WHAT IT SHOWS. On April 17, 2015, the channel posted 270 videos (7a). Nearly 22 hours later it began
a run of 7,112 (7b). The colors at the start of 7b are those of 7a in the same order, with
different videos missing from each. The spoken characters are not the same, so they do not belong
to the pixels.

HOW. Common colors agree by accident, so only exact colors used at most 12 times in the whole
original series are kept. The program then looks for the longest list of such colors that occurs
in both runs in the same order. Colors in between that only one run has may be skipped, because
videos are missing.

CONTROLS, which should give a much shorter list:
   elsewhere   7a against stretches of the same length from later in 7b
   shuffled    7a against the start of 7b in random order. The openings share their colors, so
               some agreement remains; what is left above it comes from the order
   backward   7a against the start of 7b in reverse order

INPUT. videos.csv, the table on this wiki with one line for each video of the first channel.
Nothing is downloaded. Needs Python 3 and numpy.

EXPECTED. 43 colors in the same order. Elsewhere at most 7, shuffled 19, backward 10. One of the
43 pairs has the same character, as chance gives. Where a color occurs twice, another choice of
the pair gives the same 43 colors and no such character.
"""
import csv
import os
import sys
from collections import Counter

import numpy as np

FIRST_RUN = 270                   # videos in 7a
# videos of 7b that are compared: more than 7a, in case it lost more
OPENING = 330
# a colour used more often than this in the whole series is left out
RARE = 12


def read_series(name):
    """
    Color, season and character of every video of the original series, in the order of posting.
    """
    with open(name, encoding="utf-8", newline="") as file:
        rows = [row for row in csv.DictReader(file) if row["series"] == "unnamed"]
    rows.sort(key=lambda row: int(row["order"]))
    return [((row["r"], row["g"], row["b"]), row["season"], row["char"]) for row in rows]


def longest_common_list(one, other):
    """
    The longest list of colors found in both runs in the same order. Returns the pairs of places.
    length[i][j] is the length of that list for the videos from i on in one run and from j on in
    the other.
    """
    length = np.zeros((len(one) + 1, len(other) + 1), int)
    for i in range(len(one) - 1, -1, -1):
        for j in range(len(other) - 1, -1, -1):
            if one[i] == other[j]:
                length[i, j] = length[i + 1, j + 1] + 1
            else:
                length[i, j] = max(length[i + 1, j], length[i, j + 1])
    pairs, i, j = [], 0, 0
    while i < len(one) and j < len(other):
        if one[i] == other[j]:
            pairs.append((i, j))
            i, j = i + 1, j + 1
        elif length[i + 1, j] >= length[i, j + 1]:
            i += 1
        else:
            j += 1
    return pairs


def main(arguments):
    if len(arguments) != 1 or arguments[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program with -h for help.")
    series = read_series(arguments[0])
    uses = Counter(colour for colour, _, _ in series)

    def rare(videos):
        return [(colour, character) for colour, _, character in videos if uses[colour] <= RARE]

    def agreement(videos):
        return len(longest_common_list(first_colours, [colour for colour, _ in rare(videos)]))

    season = [video for video in series if video[1] == "7"]
    first, second = season[:FIRST_RUN], season[FIRST_RUN:]
    opening = second[:OPENING]
    first_rare, opening_rare = rare(first), rare(opening)
    first_colours = [colour for colour, _ in first_rare]
    print(f"7a: {len(first)} videos, {len(first_rare)} with an uncommon color")
    print(f"7b: {len(second):,} videos. Of the first {OPENING}, {len(opening_rare)} have an "
          "uncommon color")

    pairs = longest_common_list(first_colours, [colour for colour, _ in opening_rare])
    print(f"\nin the same order in both: {len(pairs)}")
    print("   the first ten:", "  ".join("%s,%s,%s" % first_colours[i] for i, _ in pairs[:10]))

    # Every start would take long and neighbouring ones overlap, so one start in 50 is tried
    later = [agreement(second[start:start + OPENING])
             for start in range(OPENING, len(second) - OPENING, 50)]
    chance = np.random.default_rng(1)
    shuffled = [agreement([opening[i] for i in chance.permutation(OPENING)]) for _ in range(20)]
    print(f"CONTROL, {len(later)} later places in 7b: {max(later)} at most, "
          f"{np.median(later):.0f} typical")
    print(f"CONTROL, the opening shuffled: {max(shuffled)} at most in 20 orders, "
          f"{np.median(shuffled):.0f} typical")
    print(f"CONTROL, the opening backward: {agreement(opening[::-1])}")

    same = sum(first_rare[i][1] == opening_rare[j][1] for i, j in pairs)
    print(f"\nthe voice says in 7a: {', '.join(sorted({video[2] for video in first}))}. "
          f"In 7b it says {len({video[2] for video in second})} different things")
    print(f"pairs of the same color with the same character: {same} of {len(pairs)}. "
          f"Chance gives about {len(pairs) / 37:.1f}")
    print("\nIf the first figure is far above all controls, 7b begins with the picture of 7a. "
          "That the"
          "\ncharacters differ shows that they were not worked out from the colors.")


if __name__ == "__main__":
    main(sys.argv[1:])
