"""Left side: which twins has it that the right side lacks?   PY left.py > left.txt"""
from collections import Counter, defaultdict; import os
H = os.path.dirname(os.path.abspath(__file__)); P = {"L": {}, "R": {}}
for l in list(open(H + "/pairs.tsv"))[1:]: s, _, k, j, d, z, lag = l.split(); P[s][int(k), int(j), int(d)] = float(z), float(lag)
own = [(k, j, d, z, lag) for (k, j, d), (z, lag) in P["L"].items() if k < j and P["R"].get((k, j, d), (0,))[0] < .7 ]
print("pairs (likeness 0.7 or more) on the left:", sum(k < j for k, j, d in P["L"]), "; not on the right:", len(own))
for d in (1, -1):
    g = defaultdict(list)
    for k, j, e, z, lag in own:
        if e == d: g[j - k if d > 0 else j + k].append((k, z, lag))
    print("forwards, moved by" if d > 0 else "turned, sum of places")
    for m, v in sorted(g.items(), key=lambda q: -len(q[1]))[:25]: print("  ", m, len(v), "blocks", min(q[0] for q in v), "to", max(q[0] for q in v), "mean likeness %.2f, lag %.1f ms" % (sum(q[1] for q in v) / len(v), sum(q[2] for q in v) / len(v)))
