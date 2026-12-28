"""e_or_s.py   Added later: can texts made by the edit control (E) score as well for the rival S as the poem does?   nice -n 19 python3 -B e_or_s.py > e_or_s.txt"""
import random
from layout import *
rnd = random.Random(4); TE, TS = pieces("E"), pieces("S"); lead = lambda seen: bits(*fit(TE, seen)[:3]) - bits(*fit(TS, seen)[:3]); real = lead(SEEN); print("poem: S ahead of E by %.1f bits" % real)
def make(move, single, after_jump, forget=.015, at_word=.015):
    s = [0] * (M - 1); a = 0; was = False
    while a < M:
        n = move(a) if rnd.random() < (after_jump if was else single) else arrow(a); was = n > arrow(a); a = n
        if a < M: s[a - 1] = int(rnd.random() >= (at_word if T[a].isalpha() and T[a - 1] in " \n" else forget))
    return observe(s)
for text, *how in (("E, even chance 0.16", RIGHT["E"], .16, .16), ("E, 0.13 after an arrow, 0.36 after a jump", RIGHT["E"], .13, .36), ("E, even chance 0.13, block forgotten before 15% of words", RIGHT["E"], .13, .13, 0, .15), ("S, even chance 0.12", RIGHT["S"], .12, .12)):
    L = sorted(lead(make(*how)) for _ in range(1000)); print("made by %s: S ahead by %.1f in the middle, %.1f at most; at least as far as in the poem in %d of 1000" % (text, L[500], L[-1], sum(x >= real - 1e-9 for x in L)))
