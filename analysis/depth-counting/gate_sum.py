"""The gate counted.   PYTHON -B gate_sum.py gate.tsv > gate.txt"""
import sys, numpy as np
from lib import right
T = [l.split("\t") for l in open(sys.argv[1]).read().splitlines()[1:]]; nm = dict(A="counting", B="alphabet", C="series' own reading", D="one man's words from talk", R="words in no order", O="one word said again")
for k in "ABCDRO":
    t = [q for q in T if q[0] == k]; w = [int(q[4]) for q in t]; v = np.array([[float(a) for a in q[5:]] for q in t]); miss, z, d, lim = v[:, 0], v[:, 1], v[:, 2], v[:, 3]; over = z > lim; h = (v[:, 4] > v[:, 5]) & (v[:, 6] > v[:, 7]); two = (v[:, 8] >= 2) | np.isnan(v[:, 8]); lev = v[:, 9] > v[:, 10]; r = np.array([bool(a) and right(int(b), a) for a, b in zip(w, d)])
    print(f"{k} {nm[k]}: lists {len(t)} | above the 99% line {over.sum()} | and right distance {(over & r).sum()} | score lowest {z.min():.1f}, middle {np.median(z):.1f}, highest {z.max():.1f} | words missed by the search for events {miss.mean()*100:.1f}% | marks 1, 3, 4, 5 together, any distance {(over & h & two & lev).sum()}, with the right one {(over & h & two & lev & r).sum()} (halves {h.sum()}, double {two.sum()}, without level and pitch {lev.sum()})")
    if k in "ABCD": print("   distances found:", " ".join(f"{int(b)}/{a}{'' if o else '-'}" for a, b, o in zip(w, d, over)))
