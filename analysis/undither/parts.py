"""Which averages does the vote owe its gain to? Report blocks, 8 leave-out sets, each panel's own vote setting. (Change 5)   PY -B analysis/undither/parts.py > analysis/undither/parts.txt"""
import sys, json; sys.path.insert(0, "analysis/undither")
from choose import *; import panels
f = lambda n: n.replace(",", "").replace(" ", "-"); SETS = {"round only": [b for b in BANK if b[2] == 0 and b[0] == b[1]], "round and broad lines (2 and 4 across)": [b for b in BANK if b[1] >= 2 or b[0] == b[1]], "all": BANK}
for n, p in panels.load().items():
    y, C = p["y"], p["C"]; r = json.load(open(f"analysis/undither/settings-{f(n)}.json")); v = next(k for k in r["kinds"] if k[0] == "vote"); ch, _ = blocks(*y.shape); R = {k: [] for k in ("plain", *SETS)}
    for s in range(8):
        z, o = held(y, s); R["plain"].append(1000 * ll(next(q for _, q in fits(z, C, [tuple(r["base"])])), y, o & ~ch).mean())
        for k, b in SETS.items(): R[k].append(1000 * ll(vote(z, len(C), 1., [(v[1], v[2])], b)[0], y, o & ~ch).mean())
    print(n + ": " + "; ".join("%s %+.2f (spread %.2f)" % (k, np.mean(d := np.array(R[k]) - R["plain"]), d.std(ddof=1)) for k in SETS), flush=True)
