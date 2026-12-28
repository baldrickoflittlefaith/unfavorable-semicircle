"""Reads HOLDOUT without being given a word of the poem. Written to be read.

    python3 solve_holdout.py HOLDOUT.webm              reads pieces 3,001 to 4,560
    python3 solve_holdout.py HOLDOUT.webm text.txt     also compares with the reading of read_holdout.py
    python3 solve_holdout.py --first 901 HOLDOUT.webm text.txt      another stretch of 1,560 pieces

THE QUESTION. read_holdout.py takes its key from the opening of the poem, which was known from
other videos. Would the sound give the same text to somebody who does not know the poem?

HOW. 1. The sound is cut into pieces of 1.000139 seconds, and equal pieces get the same number. No
text is used. 2. The numbers are treated as a secret writing in which every number stands for one
character. The program begins with a guess, the commonest noise for the commonest character, and
changes it 60,000 times. A change stays if the result is more like English, and now and then also
if it is not, so that the search does not get stuck. It does this 12 times and keeps the best.

LIKE ENGLISH means: made of groups of four characters that are frequent in three books, azo-1.txt,
azo-4.txt and neo.txt, which other videos hold. None of them has "murkiness", "yesteryear",
"penmanship", "tommorow" or "bureaucracy".

GIVEN. The length of a piece; that the noises stand for letters and the space. Capitals have noises
of their own, so several noises may stand for one letter; the program prints small letters only.

CONTROLS. (a) The same pieces in random order. (b) Ten passages from three other books, azo-0.txt,
azo-2.txt and azo-3.txt, disguised in the same way and as long. They show how often the method works.

EXPECTED. See the box on the wiki's page HOLDOUT. Rare capitals are often wrong, because a sign
that occurs once or twice in the stretch hardly changes the score. Which start wins can depend on
the version of Python and numpy.

HISTORY. This is the third solver. The first did not meet its criterion, and the second, which used
groups of three, read 73.4%. The settings were fixed on pieces 901 to 2,460.

Needs Python 3, numpy and ffmpeg, the six books, and about two minutes.
"""
import math
import os
import random
import re
import shutil
import subprocess
import sys

import numpy as np

LEARN = ["azo-1.txt", "azo-4.txt", "neo.txt"]
KNOWN = [("azo-0.txt", (0.2, 0.4, 0.6, 0.8)), ("azo-2.txt", (0.25, 0.5, 0.75)),
         ("azo-3.txt", (0.25, 0.5, 0.75))]
SIGNS = "abcdefghijklmnopqrstuvwxyz "
FIRST, LENGTH, TURN = 3001, 1560, 708    # the stretch, and the length of the text before it returns
STARTS, STEPS = 12, 60000
RATE = 11025
PIECE = 1.000139 * RATE
MOST_KINDS = 100                         # more different noises than this cannot be a text


# ------------------------------------------------------------------ From the sound to numbers

def noises(video):
    """The number of the noise in every piece. Equal noises get one number, in the order in which
    they first appear."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0", "-ac", "1",
               "-ar", str(RATE), "-f", "f32le", "-"]
    sound = np.frombuffer(subprocess.run(command, stdout=subprocess.PIPE).stdout, "<f4")
    loud = np.flatnonzero(np.abs(sound) > 0.2)
    if len(loud) < PIECE:
        sys.exit("This sound is too short or too quiet to be HOLDOUT.")
    start, count = loud[0], round((loud[-1] - loud[0]) / PIECE)
    size, middle = 16384, int(0.9 * RATE)
    examples, kinds = [], []
    for k in range(count):
        a = start + round(k * PIECE + 0.05 * RATE)
        piece = sound[a:a + middle].astype(float)
        piece = piece - piece.mean()
        spectrum = np.fft.rfft(piece / max(np.linalg.norm(piece), 1e-9), size)
        best = -1.0
        if examples:
            products = np.fft.irfft(np.conj(examples) * spectrum, size)
            # up to 20 samples either way
            alike = np.maximum(products[:, :21].max(axis=1), products[:, -20:].max(axis=1))
            best = alike.max()
        if best >= 0.8:
            kinds.append(int(alike.argmax()))
        else:
            examples.append(spectrum)
            kinds.append(len(examples) - 1)
            if len(examples) > MOST_KINDS:
                sys.exit(f"More than {MOST_KINDS} different noises in {k + 1} pieces. This is not "
                         "HOLDOUT or RESET STRANGE YD.")
    return kinds


# ------------------------------------------------------------------ What English looks like

def plain(name):
    with open(name, encoding="latin-1") as file:
        return file.read()


def statistics():
    """The frequency of every group of four characters in the books, and of single characters."""
    text = " ".join(plain(name) for name in LEARN).lower()
    text = re.sub("[^a-z]+", " ", text)
    number = np.array([SIGNS.index(character) for character in text])
    four = number[:-3] * 27 ** 3 + number[1:-2] * 27 ** 2 + number[2:-1] * 27 + number[3:]
    counts = np.bincount(four, minlength=27 ** 4) + 0.02
    return np.log(counts / counts.sum()), np.argsort(-np.bincount(number, minlength=27))


# ------------------------------------------------------------------ The search

def solve(row, table, common):
    """The most English-like text for a row of numbers."""
    order = {}
    for sign in row:
        order[sign] = order.get(sign, 0) + 1
    order = sorted(order, key=lambda sign: -order[sign])         # the commonest first
    row = np.array([order.index(sign) for sign in row])
    groups = np.stack([row[:-3], row[1:-2], row[2:-1], row[3:]], axis=1)
    groups, times = np.unique(groups, axis=0, return_counts=True)
    a, b, c, d = groups.T

    def score(key):
        four = key[a] * 27 ** 3 + key[b] * 27 ** 2 + key[c] * 27 + key[d]
        return (times * table[four]).sum()

    chance = random.Random(1)
    best_score, best_key = -1e18, None
    signs = max(len(order), 27)              # characters without a sign wait at the end
    for _ in range(STARTS):
        key = np.zeros(signs, int)
        key[:27] = common
        key[27:] = [chance.randrange(26) for _ in range(signs - 27)]
        now = score(key)
        for step in range(STEPS):
            new = key.copy()
            one = chance.randrange(signs)
            if one < 27:                     # exchange two characters
                other = chance.randrange(27)
                new[one], new[other] = new[other], new[one]
            else:                            # a rare sign gets another letter
                new[one] = chance.randrange(26)
            then = score(new)
            heat = 30 * (1 - step / STEPS) ** 2 + 0.05
            if then > now or chance.random() < math.exp((then - now) / heat):
                key, now = new, then
        if now > best_score:
            best_score, best_key = now, key.copy()
    return "".join(SIGNS[best_key[sign]] for sign in row)


def agreement(one, other):
    return np.mean([x == y for x, y in zip(one, other.lower())])


# ------------------------------------------------------------------ Results and controls

def disguised(name, place):
    """A passage as HOLDOUT would spell it: no punctuation, digits or line ends, capitals kept,
    and repeated until the row is as long."""
    text = plain(name)
    text = re.sub(r"\s*\n\s*", "\n", text)
    text = re.sub("[^A-Za-z \n]", "", text)
    text = re.sub(" +", " ", text).replace("\n", "")
    start = int(len(text) * place)
    passage = text[start:start + TURN]
    return (passage * 3)[:LENGTH]


def main(video, first, text_name):
    kinds = noises(video)
    print(f"{len(kinds):,} pieces, {len(set(kinds))} different noises")
    row = kinds[first - 1:first - 1 + LENGTH]
    if len(row) < LENGTH:
        sys.exit("The stretch goes beyond the end of the sound.")
    table, common = statistics()
    print(f"\nPIECES {first:,} to {first + LENGTH - 1:,}, {len(set(row))} noises, read without the poem:")
    text = solve(row, table, common)
    for i in range(0, LENGTH, 100):
        print(f"{first + i:7,}  {text[i:i + 100]}")
    shuffled = list(range(LENGTH))
    random.Random(2).shuffle(shuffled)
    wrong = solve([row[i] for i in shuffled], table, common)

    if text_name:
        right = plain(text_name)[first - 1:first - 1 + LENGTH]
        print(f"\nCOMPARED with the reading of read_holdout.py: {agreement(text, right):.1%} of the "
              "characters agree")
        seen = {}
        for mine, true in zip(text, right):
            if mine != true.lower():
                seen[(true, mine)] = seen.get((true, mine), 0) + 1
        for (true, mine), count in seen.items():
            print(f"   {true} is read as {mine!r}, {count} times")
        print(f"CONTROL (a), the same pieces in random order: "
              f"{agreement(wrong, ''.join(right[i] for i in shuffled)):.1%}")
    else:
        print("\nCONTROL (a), the same pieces in random order:")
    print(f"   {wrong[:90]}")

    print("CONTROL (b), passages of other books, disguised in the same way:")
    results = []
    for name, places in KNOWN:
        for place in places:
            true = disguised(name, place)
            found = solve(list(true), table, common)
            results.append(agreement(found, true))
            print(f"   {name} at {place:.0%}: {results[-1]:6.1%}  {found[:60]}", flush=True)
    print(f"   {sum(r >= 0.95 for r in results)} of {len(results)} reach 95%")


if __name__ == "__main__":
    arguments, first = sys.argv[1:], FIRST
    if "--first" in arguments:
        i = arguments.index("--first")
        first = int(arguments[i + 1])
        del arguments[i:i + 2]
    if len(arguments) not in (1, 2) or arguments[0] in ("-h", "--help"):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org")
    for name in arguments + LEARN + [name for name, _ in KNOWN]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r} in this folder. Run the program with -h for help.")
    main(arguments[0], first, arguments[1] if len(arguments) == 2 else None)
