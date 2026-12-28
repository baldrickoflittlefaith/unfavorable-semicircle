"""Shows that the numbers in the titles of April 10, 2016, came from the clock of a computer, and that
the clips are the beginning of the series NIL.

    python3 clock_titles.py April_10_twitter_series.md april-10.csv

The first file is the community's list of the clips with their times of posting, the second the
letter or digit spoken in each clip. Both are on the wiki's page "The April 10 series". The
program needs Python 3 and numpy. It downloads nothing and opens no video.

TEST 1, THE CLOCK. A program that needs a random number usually starts its generator from the
clock. In the .NET Framework, Microsoft's platform for Windows programs, that is the number of
milliseconds since the computer was switched on. The same moment then always gives the same
number. A title such as 531315 fits about 2,148 of the 2,147,483,647 possible moments. One thing
is unknown: when the computer was switched on. The program finds it from every second title, as
the moment that fits the most of them, and then tries it on the OTHER titles. A title fits if its
number was drawn within the same 4 seconds before its posting.
   CONTROLS: the same titles in random order, and the second number of the generator.

TEST 2, NIL. The characters of the series NIL come from the same generator, started once. The
program calculates the first 949 and looks for the longest row of characters that both lists have
in the same order, with gaps allowed.
   CONTROLS: the characters of April 10 shuffled, and the next 949 characters of NIL.

EXPECTED. 332 of the 334 titles used, and 331 of the 334 others; 1 and 2 in the controls. In test
2, 667 of 668 characters are in the order of NIL, and about a third in the controls.
"""
import csv
import datetime
import os
import re
import sys

import numpy as np

M = 2147483647                       # the generator counts from 0 to M
TITLES = 1000000                     # the titles run from 0 to 999,999
WINDOW = 4000                        # milliseconds
NIL_START = 205360484                # the starting number of NIL, found by this project
NIL_PLACES = 949
FILES = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# ------------------------------------------------------------------ The two lists

def read_times(name):
    """[(time of posting in milliseconds, number in the title)], in the order of posting."""
    with open(name, encoding="utf-8") as file:
        text = file.read().replace("04:3 0:44", "04:30:44")           # a slip in the list
    clips = {}
    for time, title in re.findall(r"\| Twitter\s+\| (\S+ \S+)\s+\| \S*?(\d+)\s+\| \d+", text):
        moment = datetime.datetime.fromisoformat(time + "+00:00")
        # one title is listed twice; its first time counts
        clips[int(title)] = min(clips.get(int(title), 10 ** 15), int(moment.timestamp()) * 1000)
    return sorted((time, title) for title, time in clips.items())


def read_characters(name):
    with open(name, encoding="utf-8", newline="") as file:
        return {int(row["number"]): row["transcript"] for row in csv.DictReader(file)}


# ------------------------------------------------------------------ The generator of .NET

def random_numbers(start, how_many):
    """The numbers from 0 to M that the generator gives after a start, one after another."""
    table = [0] * 56                                                  # place 0 is not used
    current, following = 161803398 - start, 1
    table[55] = current
    for i in range(1, 55):
        place = 21 * i % 55
        table[place] = following
        following = (current - following) % M
        current = table[place]
    for _ in range(4):                                                # four rounds of mixing
        for i in range(1, 56):
            table[i] = (table[i] - table[1 + (i + 30) % 55]) % M
    row = table[1:]
    for _ in range(how_many):                      # each is the 55th before it less the 34th
        row.append((row[-55] - row[-34]) % M)
    return row[55:]


def starts_that_give(title, draw):
    """Every starting number after which the generator gives this title as its first number
    (draw 0) or its second (draw 1).
    """
    # The generator only subtracts, so its result is a x start + b, counted round at M.
    b = random_numbers(0, draw + 1)[draw]
    a = (random_numbers(1, draw + 1)[draw] - b) % M
    # a title is the result divided by M, times 1,000,000, without the fraction
    results = np.arange(-(-title * M // TITLES), -(-(title + 1) * M // TITLES))
    return (results - b) % M * pow(a, -1, M) % M


# ------------------------------------------------------------------ Test 1: the clock

def possible_switch_ons(clips, draw):
    """For each clip and each fitting start: the distance from the time of posting, and the clip."""
    distances, owners = [], []
    for index, (time, title) in enumerate(clips):
        starts = starts_that_give(title, draw)
        distances.append((starts - time) % M)
        owners.append(np.full(len(starts), index))
    return np.concatenate(distances), np.concatenate(owners)


def find_switch_on(clips, draw):
    """The 4 seconds into which the most clips fall: (their beginning, number of clips)."""
    distances, owners = possible_switch_ons(clips, draw)
    order = np.argsort(distances)
    distances, owners = distances[order], owners[order]
    ends = np.searchsorted(distances, distances + WINDOW)
    best = int(np.argmax(ends - np.arange(len(distances))))
    return int(distances[best]), len(set(owners[best:ends[best]].tolist()))


def count_fits(clips, beginning, draw):
    distances, owners = possible_switch_ons(clips, draw)
    return len(set(owners[(distances - beginning) % M < WINDOW].tolist()))


def test_the_clock(clips):
    used, others = clips[::2], clips[1::2]
    titles = np.random.default_rng(0).permutation([title for _, title in others])
    mixed = [(time, int(title)) for (time, _), title in zip(others, titles)]
    print("1. THE CLOCK. Titles that fit one and the same moment of switching on")
    for draw, name in enumerate(("first number of the generator", "CONTROL, second number")):
        beginning, count = find_switch_on(used, draw)
        print(f"   {name}: {count} of the {len(used)} titles used to find it, "
              f"{count_fits(others, beginning, draw)} of the {len(others)} others")
        if draw == 0:
            print(f"   CONTROL, the others in random order: {count_fits(mixed, beginning, 0)} "
                  f"of {len(others)}")


# ------------------------------------------------------------------ Test 2: NIL

def longest_common_row(one, other):
    """How many characters both texts have in the same order, if any may be left out."""
    other = np.array(list(other))
    best = np.zeros(len(other) + 1, int)                  # best[k]: with the first k of the other
    for character in one:
        extended = np.where(other == character, best[:-1] + 1, 0)
        best[1:] = np.maximum.accumulate(np.maximum(best[1:], extended))
    return int(best[-1])


def test_nil(clips, characters):
    spoken = "".join(characters[title] for _, title in clips if title in characters)
    numbers = random_numbers(NIL_START, 2 * NIL_PLACES)
    nil = "".join(FILES[int(number / M * 36)] for number in numbers)
    first, following = nil[:NIL_PLACES], nil[NIL_PLACES:]
    mixed = "".join(np.random.default_rng(1).permutation(list(spoken)))
    print("\n2. NIL. Characters of April 10, in the order of posting, that NIL has in this order")
    print("   April 10 begins:", spoken[:60], "\n   NIL begins:     ", nil[:60])
    for name, one, other in ((f"places 0 to {NIL_PLACES - 1} of NIL", spoken, first),
                             ("CONTROL, characters shuffled", mixed, first),
                             (f"CONTROL, the next {NIL_PLACES} places", spoken, following)):
        print(f"   {name}: {longest_common_row(one, other)} of {len(spoken)}")


def main(list_of_times, list_of_characters):
    clips = read_times(list_of_times)
    if len(clips) < 100:
        sys.exit(f"{list_of_times!r} does not hold the list of clips with their times.")
    print(f"{len(clips)} clips with a known time\n")
    test_the_clock(clips)
    test_nil(clips, read_characters(list_of_characters))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(print(__doc__))
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r}. Without arguments the program prints help.")
    main(*sys.argv[1:])
