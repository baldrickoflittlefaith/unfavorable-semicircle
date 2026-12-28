"""The extra in CHECKS.txt: every pair, ranked.   python3 -I allpairs.py > allpairs.txt"""
import collections; from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; V = collections.defaultdict(dict); I = {}
for f in sorted((H / "work").glob("all-?.tsv")):
    for l in open(f): v = l.rstrip("\n").split("\t"); V[v[2], v[3]][v[0], v[1]] = float(v[4]); I[v[0], v[1], v[2], v[3]] = v[5:]
Z = collections.defaultdict(list)
for k, d in V.items():
    own = collections.defaultdict(list)
    for p, s in d.items(): own[p[0]].append(s); own[p[1]].append(s)
    st = {n: (np.median(x), 1.48 * np.median(abs(np.array(x) - np.median(x)))) for n, x in own.items()}
    for p, s in d.items(): Z[p].append((min((s - st[n][0]) / st[n][1] for n in p), s, *k))
o = sorted(Z, key=lambda p: -max(Z[p])[0]); print(len(o), "pairs. Score = spreads above the middle in the poorer of the two rows; then likeness, kind, size, turn (0-3 quarter turns, 4-7 mirrored), centre x, y, sign, piece")
for i, p in enumerate(o):
    if i < 15 or p == ("LOCK-2022", "BROTHER"): z = max(Z[p]); print(i + 1, *p, f"{z[0]:.2f} {z[1]:.3f}", *z[2:], *I[(*p, *z[2:])], sep="\t")
