"""Asks whether the letters spoken in the videos look like a text or like random picks.
Written to be read.

    python3 letters_as_random.py videos.csv            the original series and BRILL
    python3 letters_as_random.py videos.csv nil.txt    the same, and BRILL against the series NIL

THE QUESTION. Most clips say one letter or digit. In the order of posting, do they form a text?

TEST 1, COUNTS. English uses E a hundred times as often as Z. Swapping letters for others, or
putting them in another order, does not hide this. The unevenness of the counts is measured
(chi-square: the squared differences from equal counts, divided by the expected count and added
up).
TEST 2, NEIGHBORS. In English a T is often followed by H. The unevenness of all pairs is measured
in the same way, against what the counts alone would give.
TEST 3, WHAT COULD HIDE. Pieces of English are planted among random characters. How long must a
piece be for test 1 to notice it?
TEST 4, THE SAME PICTURE TWICE. BRILL and NIL draw nearly the same picture. If the letters belonged
to the pixels, videos of the same number would say the same letter.

CONTROLS. English text of the same length, which should fail tests 1 and 2, and random characters.

INPUT. videos.csv, the table on this wiki with the character of every video of the first channel,
and for test 4 nil.txt, the transcript of NIL that tomasfra made in 2016, in which the place of a
character is the number of its clip. one_recording.py shows with real clips how the characters were
read. The English is taken from the manual that comes with Python. Nothing is downloaded.
Needs Python 3 and numpy.

EXPECTED. The series look like random picks and English does not. THIS DOES NOT SHOW THAT THERE IS
NO MESSAGE: good encryption looks random too, and test 3 shows that a short text would not be
noticed.
"""
import csv
import os
import sys
from pydoc_data.topics import topics

import numpy as np

# those that use all characters
TEN_SEASONS = ("2", "3", "4", "5", "7b", "8", "11", "13", "14", "16")
# a clip that plays the whole reading: written *
READING = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
chance = np.random.default_rng(1)


# ------------------------------------------------------------ The characters

def read_table(name):
    """The characters of each of the ten seasons, and those of BRILL by number."""
    with open(name, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    # BRILL cuts the whole reading off after "A, B, C"
    sign = {READING: "*", "ABC": "*"}
    seasons, brill, videos_of_7 = {}, {}, 0
    for row in sorted(rows, key=lambda row: int(row["order"])):
        character = sign.get(row["char"], row["char"])
        # . is not one character
        character = character if len(character) == 1 else "."
        if row["series"] == "brill":
            brill[int(row["number"])] = character
            continue
        season = row["season"]
        if season == "7":                            # 7a, the first 270 videos, says only 0 and 1
            videos_of_7 += 1
            season = "7a" if videos_of_7 <= 270 else "7b"
        if season in TEN_SEASONS:
            seasons[season] = seasons.get(season, "") + character
    return list(seasons.values()), brill


def english(length):
    text = "".join(c for c in " ".join(topics.values()).upper() if c.isascii() and c.isalnum())
    if length > len(text):
        sys.exit("The manual of this version of Python is too short for the comparison.")
    return text[:length]


# ------------------------------------------------------------ Tests 1 and 2

def unevenness(counts):
    expected = counts.sum(axis=-1, keepdims=True) / counts.shape[-1]
    return ((counts - expected) ** 2 / expected).sum(axis=-1)


def pair_unevenness(pieces, kinds):
    """Pairs are counted inside each piece only. A clip that could not be read makes no pair."""
    index = {character: i for i, character in enumerate(kinds)}
    grid = np.zeros((len(kinds), len(kinds)))
    for piece in pieces:
        for one, other in zip(piece, piece[1:]):
            if one in index and other in index:
                grid[index[one], index[other]] += 1
    expected = grid.sum(axis=1, keepdims=True) * grid.sum(axis=0) / grid.sum()
    return ((grid - expected) ** 2 / expected).sum(), int((grid == 0).sum())


def shuffle(pieces):
    """The same characters in random order, for the pairs. The counts stay as they are."""
    return ["".join(piece[i] for i in chance.permutation(len(piece))) for piece in pieces]


def test_order(name, pieces):
    text = "".join(pieces).replace(".", "")
    kinds = sorted(set(text))
    counts = np.array([text.count(character) for character in kinds])
    rare, common = kinds[counts.argmin()], kinds[counts.argmax()]
    print(f"\n{name}: {len(text):,} characters of {len(kinds)} kinds")
    print(f"   1. rarest {rare}, {counts.min():,} times; commonest {common}, {counts.max():,} "
          "times")
    random = chance.multinomial(len(text), [1 / len(kinds)] * len(kinds), 5000)
    low, high = np.percentile(random.min(axis=1), 2.5), np.percentile(random.max(axis=1), 97.5)
    as_uneven = np.mean(unevenness(random) >= unevenness(counts))
    print(f"      random picks usually stay between {low:.0f} and {high:.0f}; "
          f"{as_uneven:.0%} of random series are as uneven or more")
    value, never = pair_unevenness(pieces, kinds)
    copies = [pair_unevenness(shuffle(pieces), kinds)[0] for _ in range(20)]
    print(f"   2. unevenness of the pairs {value:,.0f}; shuffled, {min(copies):,.0f} to "
          f"{max(copies):,.0f}. "
          f"{never} of {len(kinds) ** 2:,} pairs never occur")


# ------------------------------------------------------------ Test 3

def test_planted(length):
    print(f"\n3. ENGLISH PLANTED among {length:,} random characters of 37 kinds. How often test "
          "1 notices "
          "it,\n   at a limit that random series pass in 1 of 100 cases:")
    limit = np.percentile(unevenness(chance.multinomial(length, [1 / 37] * 37, 5000)), 99)
    text = english(200000)
    letters = np.array([ord(c) - ord("A") if c.isalpha() else 26 + int(c) for c in text])
    for size in (0, 250, 500, 750, 1000, 1500, 2000):
        noticed = 0
        for _ in range(500):
            start = chance.integers(0, len(letters) - size)
            planted = np.bincount(letters[start:start + size], minlength=37)
            counts = chance.multinomial(length - size, [1 / 37] * 37) + planted
            noticed += unevenness(counts) > limit
        print(f"      {size:5,} characters: {noticed / 500:4.0%}")


# ------------------------------------------------------------ Test 4

def test_same_picture(brill, name):
    with open(name, encoding="utf-8") as file:
        nil = {number: character for number, character in enumerate(file.read().strip())
               if character in READING}
    single = [n for n in brill if brill[n] in READING]

    def agreement(move):
        """Of the numbers with one character in both, how many have the same."""
        both = [n for n in single if n + move in nil]
        return sum(brill[n] == nil[n + move] for n in both), len(both)

    same, both = agreement(0)
    moved = [agreement(move) for move in range(1, 21)]
    moved = [part / whole for part, whole in moved]
    print(f"\n4. BRILL AND NIL, the same picture: {both:,} numbers with a character in both")
    print(f"   the same character: {same}, or {same / both:.1%}. Chance gives about "
          f"{both / 36:.0f}, or 2.8%")
    print(f"   CONTROL, against the numbers 1 to 20 later: {min(moved):.1%} to {max(moved):.1%}")


def main(arguments):
    if len(arguments) not in (1, 2) or arguments[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    for name in arguments:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r} here. Run the program with -h for help.")
    seasons, brill = read_table(arguments[0])
    length = sum(len(season.replace(".", "")) for season in seasons)
    test_order("ORIGINAL SERIES, ten seasons", seasons)
    in_order = "".join(brill.get(n, ".") for n in range(max(brill) + 1))
    test_order("BRILL", [in_order])
    test_order("CONTROL, English", [english(length)])
    test_planted(length)
    if len(arguments) == 2:
        test_same_picture(brill, arguments[1])
    print("\nThe series behave as random picks do, and English does not. A good cipher would "
          "behave as they"
          "\ndo. That there is no message is therefore not shown.")


if __name__ == "__main__":
    main(sys.argv[1:])
