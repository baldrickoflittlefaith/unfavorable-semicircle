"""Tests whether the title words were drawn evenly from a dictionary, and whether the titles that
are numbers look like even draws. Written to be read.

    python3 title_words.py titles.tsv en_US.dic cracklib-small videos.csv

FILES. titles.tsv: the 56 different words in the titles of the accepted accounts. Words made from
another title (DELOCK, RELOCK, REDLOC, RESQEN) are left out. en_US.dic: the spelling dictionary of
the program Hunspell. cracklib-small: a list of words that a password should not be. videos.csv:
this wiki's table of the videos of the original series.

WHAT IT SHOWS. The words are much shorter than words drawn evenly from the dictionary. The numbers
repeat about as often as even draws from 0 to 999,999 would.

HOW. 1. The entries of the lists that consist of small letters are counted, and the title words
found in them. 2. The mean length of the words found in the first list is compared with that of
10,000 even draws of as many entries. 3. Pairs of equal numbers among the titles are counted.

GIVEN. The lists.

CONTROLS. 2: a draw from the dictionary is tested in the same way, 1,000 times: how often does it
fall outside the middle 95%? 3: the number of pairs in 200 sets of random numbers.

EXPECTED. 46 of 56 words are in a list. Mean length 4.7 letters, and 8.1 in even draws (95% of them
7.3 to 9.0). 1,181 pairs of equal numbers, and between about 1,100 and 1,250 in random ones.

WHAT IT DOES NOT SHOW. That a person chose the words. A program that draws from a list of common
words would give short ones too. The comparison by how common the words are needs the package
wordfreq and is made by analysis/names-page/words_test.py.

Needs Python 3 and numpy.
"""
import csv
import os
import re
import sys

import numpy as np


def entries(name):
    """The words in small letters, without what the dictionary writes behind a stroke."""
    with open(name, encoding="utf-8", errors="replace") as file:
        words = {line.split("/")[0].strip() for line in file}
    return sorted(word for word in words if re.fullmatch("[a-z]{2,}", word))


def pairs(numbers):
    count = np.unique(numbers, return_counts=True)[1]
    return int((count * (count - 1) // 2).sum())


def main(titles, dictionary, second_list, videos):
    with open(titles, encoding="utf-8", newline="") as file:
        words = [word.lower() for row in csv.DictReader(file, delimiter="\t")
                 for word in row["words"].split()]
    first, second = entries(dictionary), entries(second_list)
    found = [word for word in words if word in set(first)]
    neither = [word for word in words if word not in set(first) | set(second)]
    print(f"1. lists of {len(first):,} and {len(second):,} words. Of {len(words)} title words "
          f"{len(words) - len(neither)} are in at least one, {len(found)} of them in the first")
    print("   in neither:", " ".join(neither).upper())

    chance = np.random.default_rng(1)
    lengths = np.array([len(word) for word in first])

    def draws(times):
        return np.array([chance.choice(lengths, len(found), replace=False).mean()
                         for _ in range(times)])

    even = draws(10000)
    low, high = np.percentile(even, (2.5, 97.5))
    print(f"2. mean length of the {len(found)} words: {np.mean([len(w) for w in found]):.2f} letters. "
          f"Even draws: {even.mean():.2f}, 95% from {low:.2f} to {high:.2f}, shortest {even.min():.2f}")
    outside = draws(1000)
    print(f"   CONTROL, 1,000 further even draws: {((outside < low) | (outside > high)).mean():.1%} "
          "fall outside")

    with open(videos, encoding="utf-8", newline="") as file:
        numbers = np.array([int(row["number"]) for row in csv.DictReader(file)
                            if row["series"] == "unnamed" and row["number"]])
    random = [pairs(chance.integers(0, 1000000, len(numbers))) for _ in range(200)]
    print(f"3. {len(numbers):,} titles from {numbers.min()} to {numbers.max()}: {pairs(numbers):,} "
          f"equal pairs. CONTROL, random numbers: {np.mean(random):,.0f}, 95% from "
          f"{np.percentile(random, 2.5):,.0f} to {np.percentile(random, 97.5):,.0f}")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    for file_name in sys.argv[1:]:
        if not os.path.isfile(file_name):
            sys.exit(f"There is no file {file_name!r} in this folder.")
    main(*sys.argv[1:])
