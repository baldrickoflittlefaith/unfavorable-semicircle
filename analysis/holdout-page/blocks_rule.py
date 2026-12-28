"""blocks_rule.py > blocks_rule.txt : does a fixed number of stored characters, silent ones included, explain where the 23 blocks of HOLDOUT end?
Plan, rival, control and mark: CHECKS-blocks.txt. Reads poem.txt (the lines with their marks) and join_order.txt. Run from the project folder. Needs numpy."""
import re
import numpy as np
raw = [l.replace("[", "").replace("]", "").rstrip() for l in open("analysis/poem/poem.txt").read().split("\n") if l.strip()]
raw[14] += " bureaucracy belated"; raw[15] = raw[15].replace("comes wind", "comes at a cost and wind"); raw[17] += " "
assert len(raw) == 19 and "abrasive, the bureaucracy" in raw[14], raw[14:18]
heard, marks, ends = [], [], []                 # the text as heard; before how many heard characters each mark and line end stands
for line in raw:
    for c in line:
        if c in ",.": marks.append(len(heard))
        else: heard.append(c)
    ends.append(len(heard))
N = len(heard); print("heard characters in a turn", N, "| marks", len(marks), "| line ends", len(ends)); assert N == 708
table = re.findall(r"^ +(\d+) +(\d+) +\d+ +(\d+)   [+-]\d+$", open("analysis/holdout-page/join_order.txt").read(), re.M)
assert len(table) == 23
border = np.array([int(t[1]) for t in table[1:]] + [int(table[-1][1]) + int(table[-1][2]) + 1])
TOTAL = 8 * N
def rule(silent, M, lost_first):                # silent[i]: silent characters directly before heard character i (0 to 8 turns)
    place = np.arange(TOTAL) + np.cumsum(silent)     # place of each heard character in the stored text
    b = np.searchsorted(place, M * np.arange(1, 24)) # first heard character of each following file
    return b + (1 if lost_first else 0)
def per_turn(points, weights, extra):
    s = np.zeros(N + 1, int); np.add.at(s, points, weights); s[N] += extra
    t = np.tile(s[:N], 8); t[N::N] += s[N]; return t
def search(marks, ends):
    out = []
    for e in (0, 1, 2):
        for m in (0, 1):
            for x in range(5):
                s = per_turn(np.array(marks + ends), np.array([m] * len(marks) + [e] * len(ends)), x)
                for M in range(236, 276):
                    for lost in (0, 1):
                        b = rule(s, M, lost); out.append((int((b == border).sum()), -int(np.abs(b - border).sum()), M, e, m, x, "first" if lost else "last"))
    return sorted(out, reverse=True)
best = search(marks, ends)
print("exact borders of 23, minus the sum of the misses, M, characters in a line end, marks counted, extra between turns, noise lost")
for r in best[:12]: print("  ", r)
print("rival, only heard characters counted, best:", max(r for r in best if r[3] == r[4] == r[5] == 0))
R = np.random.default_rng(1); c = []
for _ in range(1000):
    p = R.integers(0, N + 1, len(marks) + len(ends)).tolist(); c.append(search(p[:len(marks)], p[len(marks):])[0][0])
c = np.array(c); print("1,000 texts with the silent characters at random places: best %d, middle %d" % (c.max(), np.median(c)))
