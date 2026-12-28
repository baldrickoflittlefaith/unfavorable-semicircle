"""Is what the right side plays outside reading A the same reading as S on the left?   PY readings.py > readings.txt"""
import os; H = os.path.dirname(os.path.abspath(__file__))
R_ = [l.split() for l in list(open(H + "/placed.tsv"))[1:]]; S_ = [l.split() for l in list(open(H + "/smap.tsv"))[1:]]
s = {k: (round(float(u) + k * 0 - (k - int(a)), 2) if d == "-" else None, float(z)) for a, b, c, d, u, v, z in S_ if float(z) >= .04 for k in range(int(a), int(b) + 1)}
P = {}
for l in list(open(H + "/pairs.tsv"))[1:]:
    q, _, k, j, d, z, lag = l.split()
    if q == "R" and float(z) >= .8: P.setdefault(int(k), set()).add(int(j))
r = {k: (round(float(u) + (k - int(a)) * (1 - 2 * int(d)), 2), st) for a, b, u, v, d, st in R_ for k in range(int(a), int(b) + 1)}
NOTA = [(255, 353), (809, 853), (861, 875), (1061, 1102), (1114, 1151), (1268, 1321), (1546, 1608)]; t = {"A": [0, 0], "not A": [0, 0]}
for k, (m, st) in r.items():
    if st == "OPEN" or k not in s or s[k][0] is None: continue
    g = "not A" if any(a <= k <= b for a, b in NOTA) or m > 614 else "A"; t[g][1] += 1; t[g][0] += abs(m - s[k][0]) < .02
for g, (a, n) in t.items(): print(f"right side in reading {g}: {n} blocks where S is placed too; same source place at the same time in {a} = {a / n:.0%}")
al = {round(m, 2) for k, (m, st) in r.items() if st != "OPEN"} | {v[0] for v in s.values() if v[0] is not None}; print(f"source places heard on either side: {len(al)}, from {min(al)} to {max(al)}; of the {1662 + 1} places from -1 to 1661 {len(al) / 1663:.0%}")
