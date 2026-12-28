"""Shows that the sound of HOLDOUT was joined from 23 blocks in the wrong order: 0, 1, 10 to 19, 2,
20 to 22, 3 to 9. A computer puts numbers in this order when it sorts them as text, letter by
letter. Written to be read.

    python3 read_holdout.py HOLDOUT.webm text.txt      reads the sound and saves the bare text
    python3 holdout_order.py text.txt                  this program

HOW. HOLDOUT says a text of 708 characters over and over, one character a second. 1. The program
finds one round of this text in text.txt itself: after every 14 characters it takes the character
that follows them most often, until it is back at the beginning. 2. It follows the 5,495
characters along the round and notes every place where the next character is not the expected one:
one character is missing, or the text jumps. These places divide the sound into blocks. 3. For
each block it notes at which of the 708 characters it begins. If the text was cut into pieces of
240 characters, block number k must begin at character 240 x k, counted round and round. This
tells the number of each block. 240 characters last four minutes.

GIVEN. That blocks have 240 characters. The poem is not given.

CONTROLS. The blocks in the order in which they are played; numbers that begin at 1; and 100,000
random orders.

EXPECTED. 23 blocks of 237 to 242 characters. In the order of text all 23 begin within 3 characters
of 240 x k. As played 2, numbered from 1 13, random orders 8 at most.

Needs Python 3 only.
"""
import os
import random
import sys
from collections import Counter

BEFORE = 14                                        # characters that decide the next one
LENGTH = 240                                       # characters in a block
NEAR = 3


def one_round(text):
    """The text that is repeated, found by the most frequent continuation."""
    follows = {}
    for place in range(len(text) - BEFORE):
        follows.setdefault(text[place:place + BEFORE], Counter())[text[place + BEFORE]] += 1
    start = text[:BEFORE]
    result = start
    while result[-BEFORE:] != start or len(result) == BEFORE:
        if len(result) > len(text) or result[-BEFORE:] not in follows:
            sys.exit("No round was found. Is this the text saved by read_holdout.py?")
        result += follows[result[-BEFORE:]].most_common(1)[0][0]
    return result[:-BEFORE]


def find_blocks(text, turn):
    """For each block: its first place in the text, and the character of the round there."""
    twice = turn * 2
    blocks, at = [(0, 0)], 0
    for place, character in enumerate(text):
        if character != twice[at]:
            following = text[place:place + BEFORE]
            at = twice.find(following)
            if at < 0:
                sys.exit(f"The text at character {place} was not recognized.")
            blocks.append((place, at))
        at = (at + 1) % len(turn)
    return blocks


def fitting(begins, numbers, turn):
    """How many blocks begin at 240 x their number, within 3 characters."""
    apart = [(begin - LENGTH * number) % turn for begin, number in zip(begins, numbers)]
    return sum(min(distance, turn - distance) <= NEAR for distance in apart)


def main(name):
    with open(name, encoding="utf-8") as file:
        text = file.read().strip("\n")
    turn = one_round(text)
    print(f"{len(text):,} characters, a round of {len(turn)}")
    blocks = find_blocks(text, turn)
    places = [place for place, _ in blocks] + [len(text)]
    begins = [begin for _, begin in blocks]
    lengths = [after - before for before, after in zip(places, places[1:])]
    count = len(blocks)
    print(f"{count} blocks of {min(lengths)} to {max(lengths)} characters")
    as_text = sorted(range(count), key=str)
    print("   played   minute   begins at character   number   240 x number, less whole rounds")
    for k, (place, begin) in enumerate(blocks):
        print(f"   {k:6}   {place / 60:6.1f}   {begin:19}   {as_text[k]:6}   "
              f"{LENGTH * as_text[k] % len(turn):12}")
    from_one = [number - 1 for number in sorted(range(1, count + 1), key=str)]
    print(f"\nblocks that begin where their number says, of {count}")
    print(f"   numbers in the order of text, from 0: {fitting(begins, as_text, len(turn))}")
    print(f"   CONTROL, as played: {fitting(begins, range(count), len(turn))}")
    print(f"   CONTROL, in the order of text, but from 1: {fitting(begins, from_one, len(turn))}")
    chance = random.Random(1)
    best = max(fitting(begins, chance.sample(range(count), count), len(turn))
               for _ in range(100000))
    print(f"   CONTROL, the best of 100,000 random orders: {best}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r}. read_holdout.py makes it from the video.")
    main(sys.argv[1])
