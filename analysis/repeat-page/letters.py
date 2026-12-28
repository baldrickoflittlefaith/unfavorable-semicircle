"""Asks whether the letters spoken in the first series look like a text or like random picks.
Written to be read.

    python3 letters.py        reads letters.txt, which must lie in the same folder. Nothing is downloaded

Needs Python 3 and numpy.

letters.txt has one line for each of ten seasons of the original series: the characters spoken, in the order
of posting. * is a clip that plays the whole reading, and . a clip that could not be read. voice.py shows how
the characters were obtained.

The comparison is English text of the same length. It is taken from the manual that comes with Python, so that
nothing need be downloaded. ASSUMED: a text would use some characters much more often than others, and some
pairs of neighbours much more often than others. Swapping every letter for another would change neither.
"""
from collections import Counter

import numpy as np
from pydoc_data.topics import topics
import os
import sys

if "-h" in sys.argv or "--help" in sys.argv:
    sys.exit(print(__doc__))

chance = np.random.default_rng(1)


def report(name, pieces):
    """`pieces` are strings. Clips without a character (.) are not counted, and make no pairs."""
    single = Counter(c for piece in pieces for c in piece if c != ".")
    pairs = Counter(a + b for piece in pieces for a, b in zip(piece, piece[1:]) if "." not in (a, b))
    kinds, total = sorted(single), sum(single.values())
    print(f"{name}: {total} characters of {len(kinds)} kinds")

    # Test 1. How often each character occurs, against 2,000 series of equally likely random picks
    random_counts = chance.multinomial(total, [1 / len(kinds)] * len(kinds), 2000)
    low = np.percentile(random_counts.min(axis=1), 2.5)
    high = np.percentile(random_counts.max(axis=1), 97.5)
    (common, most), (rare, least) = single.most_common()[0], single.most_common()[-1]
    print(f"   rarest {rare}, {least} times; random picks seldom under {low:.0f}")
    print(f"   commonest {common}, {most} times; random picks seldom over {high:.0f}")

    # Test 2. How uneven the pairs are. Expected is what the counts alone would give, if no character had any
    # influence on the next. Unevenness adds up (counted - expected) squared / expected, over all pairs
    grid = np.array([[pairs[a + b] for b in kinds] for a in kinds], float)
    expected = grid.sum(axis=1, keepdims=True) * grid.sum(axis=0) / grid.sum()
    unevenness = ((grid - expected) ** 2 / expected).sum()
    by_luck = (len(kinds) - 1) ** 2
    print(f"   unevenness of the pairs {unevenness:.0f}. Random picks: about {by_luck}, "
          f"give or take {(2 * by_luck) ** 0.5:.0f}")
    print(f"   commonest pair {pairs.most_common(1)[0]}; {(grid == 0).sum()} of {len(kinds) ** 2} pairs never occur")


if not os.path.isfile("letters.txt"):
    sys.exit("letters.txt is not in this folder. It is on the same page as this program.")
with open("letters.txt") as file:
    seasons = [line.split()[1] for line in file]
report("the clips", seasons)

english = "".join(c for c in " ".join(topics.values()).upper() if c.isascii() and c.isalnum())
report("English", [english[:sum(len(season) for season in seasons)]])
