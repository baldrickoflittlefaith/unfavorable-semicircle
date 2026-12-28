"""Rebuilds the text of HOLDOUT, with its missing letters and jumps, from the poem and one rule.

    python3 rebuild_holdout.py              prints the rebuilt text
    python3 rebuild_holdout.py text.txt     also compares it with the text that read_holdout.py saved from the sound

It needs Python 3 only, no video. The rule:
  1. The poem is written again and again, with a line end after each line.
  2. It is cut into 23 files of 250 characters, numbered 0 to 22. Line ends, commas and full stops count.
  3. In each file, line ends, commas and full stops give no noise, and the last noise is lost.
  4. The files are joined in the order of their names as text: 0, 1, 10, 11 ... 19, 2, 20 ... 9."""
import sys

POEM = """By the swing of the square man
the tide of the seawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop, is an ocean in a monsoon
To generate clouds a storm becomes frightened.
A synchronized system is well distilled.
While, truth is carefully allocated
Such is a message of a simple thing.
A source of lost ancient wishes.
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasive, the bureaucracy belated
A time for new ages, comes at a cost and wind of silence
For the lost past, is a answer to hope
The future has penmanship,\x20
Ink of its work has already been split.
"""

FILES, SIZE = 23, 250
stored = (POEM * 8)[:FILES * SIZE]
files = [stored[k * SIZE:(k + 1) * SIZE] for k in range(FILES)]
noises = ["".join(c for c in f if c not in ",.\n")[:-1] for f in files]
order = sorted(range(FILES), key=str)                       # as text, "10" comes before "2"
text = "".join(noises[k] for k in order)

print("order of the files:", *order)
print("noises in each file:", *(len(noises[k]) for k in order))
for i in range(0, len(text), 100): print(f"{i + 1:5d}  {text[i:i + 100]}")
print(len(text), "characters")
if len(sys.argv) > 1:
    heard = open(sys.argv[1]).read()
    same = sum(a == b for a, b in zip(text, heard))
    print(f"Compared with {len(heard)} characters read from the sound: {same} the same, " + ("no difference." if text == heard else "THE TEXTS DIFFER."))
