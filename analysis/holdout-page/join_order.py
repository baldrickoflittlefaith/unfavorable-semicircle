"""join_order.py > join_order.txt : why the text of HOLDOUT jumps at four places. Reads marked.txt (the breaks) of this folder. Standard library only.
HOW IT AROSE: seen while the breaks were being listed for the page, 24 December 2026, not predicted. The four jumps lead to places from which other blocks had broken off.
QUESTION: the 22 breaks divide the sound into 23 blocks. Is there an order of the blocks in which every join lacks exactly one character, and what order is it?
RIVALS for the order: played order (nothing was rearranged); files numbered 0 to 22, or 1 to 23, and joined in the order of their names as text ("10" before "2"); chance."""
import re, random
rows = [(int(m[1]), m[2], m[3]) for m in re.finditer(r"^ *(\d+)  \d:\d\d:\d\d  after \d+ pieces  (missing|jump) (.*)$", open("analysis/holdout-page/marked.txt").read(), re.M)]
N, END = 708, 5495; place = 0; at = 0; blocks = []
for i, what, note in rows + [(END, "", "")]:
    blocks.append((place, i - at)); last = (place + i - at) % N                    # last = the place that would follow
    if what == "missing": place = (last + 1) % N
    if what == "jump": place = int(re.search(r"to (\d+)", note)[1]) - 1
    at = i
gap = lambda a, b: (blocks[b][0] - blocks[a][0] - blocks[a][1]) % N                # characters missing if block b follows block a
def score(order): return sum(gap(a, b) == 1 for a, b in zip(order, order[1:]))
n = len(blocks); print(__doc__, "\n"); print(n, "blocks of", min(b[1] for b in blocks), "to", max(b[1] for b in blocks), "pieces")
print("block (played order, from 0): blocks that could follow it with exactly one character missing")
for a in range(n): print("  %2d: %s" % (a, [b for b in range(n) if b != a and gap(a, b) == 1]))
def named(first):   # the played order is the order of the names as text: name of each played block, then the blocks by number
    names = sorted((str(k) for k in range(first, first + n))); return names, sorted(range(n), key=lambda j: int(names[j]))
print("\njoins, of 22, that lack exactly one character:\n   played order: %d" % score(range(n)))
for f in (0, 1): names, o = named(f); print("   files numbered from %d, joined in the order of their names: %d" % (f, score(o)))
R = random.Random(1); print("   100,000 random orders: at most", max(score(R.sample(range(n), n)) for _ in range(100000)))
names, o = named(0); print("\nplayed: " + " ".join(names)); pos = 0; print("\nIn the order of the numbers: file, first character counted from 0 in the unbroken text, 240 x number, pieces it holds")
for k, j in enumerate(o): print("  %2d  %5d  %5d  %4d   %+d" % (k, pos, 240 * k, blocks[j][1], pos - 240 * k)); pos += blocks[j][1] + 1
print("the unbroken text: %d characters with the 22 missing ones = %d turns of 708 and %d more" % (pos - 1, (pos - 1) // N, (pos - 1) % N))
