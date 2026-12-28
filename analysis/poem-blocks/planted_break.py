"""planted_break.py   How many steps against the piece rule does a text in the slots cause?   nice python3 -B analysis/poem-blocks/planted_break.py > analysis/poem-blocks/planted_break.txt
Added after planted_text.py had shown that short texts are missed by the letter scores."""
from lib import *
import planted_text as pt
from pieces import parse
print("real poem: 10 | texts of n letters from the start of the poem, the rest by the piece rule, 10 poems each: least, mean")
for L, nm in ((7, "ASCII 7"), (5, "Baudot")):
    for n in (100, 60, 40, 25, 15, 10, 6, 3):
        v = []
        for _ in range(10): b = pt.bitsof(L, n)[:pt.M_]; s = pt.natural()[0]; s[:len(b)] = b; c = pt.case(s); v.append(int(parse(c, c.b)[0]))
        print("  %s, %d letters: %d, %.0f" % (nm, min(n, pt.M_ // L), min(v), sum(v) / 10))
cu = []
for u, w in enumerate(real.inner):
    n = len(w) + 1; a = real.words[u][0]; cu.append((TEXT[slice(*real.words[u])].lower().strip(".,"), n, (ord(TEXT[a].lower()) - 97) % n))
pr = [(p, q) for p in range(len(cu)) for q in range(p) if cu[p][1] > 1 and cu[p][:2] == cu[q][:2]]
print("cut set by the first letter of the word: equal words with equal cut %d of %d; real poem 122, shuffles B 123 on average, at most 170" % (sum(cu[p][2] == cu[q][2] for p, q in pr), len(pr)))
