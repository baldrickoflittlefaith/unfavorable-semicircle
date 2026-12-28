"""made.py   Section 3, control: texts made by a known mechanism, and which one the score names.   nice -n 19 python3 -B made.py > made.txt"""
import random, collections
from layout import *
rnd = random.Random(2); NAMES = ["E", "P", "N", "VW", "Vw", "EL", "PL", "L", "K4", "S"]; TAB = {n: pieces(n) for n in NAMES}
def make(name):
    s = [0] * (M - 1); block = lambda: int(rnd.random() >= .01)     # an additional block is counted as one, so it changes nothing in the score
    if name == "R0": return observe([0 if T[i] == "\r" else int(rnd.random() >= .28) for i in range(M - 1)])
    if name in LEFT:
        e = M
        while e > 0:
            if e < M: s[e - 1] = block()
            j = LEFT[name](e); e = j if rnd.random() < .12 else e - 2 if T[e - 1] == "\n" else e - 1
    else:
        a = 0; f = RIGHT[name]
        while a < M:
            a = f(a) if rnd.random() < .12 else arrow(a)
            if a < M: s[a - 1] = block()
    return observe(s)
def name_it(seen):
    r = {n: bits(*fit(TAB[n], seen)[:3]) for n in NAMES}; full = sum(seen); r["R0"] = bits(0, 703 - full, 703); q = sorted(r, key=r.get); return q[0], r[q[1]] - r[q[0]]
for n in NAMES + ["R0"]:
    c = collections.Counter(); lead = []
    for _ in range(50): w, d = name_it(make(n)); c[w] += 1; lead += [d] if w == n else []
    print(n, "| named", dict(c), "| lead in bits over the next, least and middle: %.0f, %.0f" % (min(lead), sorted(lead)[len(lead) // 2]) if lead else "", "| passed" if c[n] >= 45 else "| NOT PASSED", flush=True)
