"""Test whether samples come in colour-tree order (Z-order / Morton: top bit of each channel, then the next bit, ...).
Prints rank correlation between time and the key for each channel order, and the median jump after sorting by it.
Usage: colourorder.py FILE.rgb[:step] ..."""
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
def key(p, order):
    k = np.zeros(len(p), np.int64)
    for b in range(7, -1, -1):
        for c in order: k = (k << 1) | ((p[:, c] >> b) & 1)
    return k
def rank(v): r = np.empty(len(v)); r[np.argsort(v, kind="stable")] = np.arange(len(v)); return r
for a in sys.argv[1:] if __name__ == "__main__" else []:
    f, _, st = a.partition(":"); p = load([f])[::int(st or 1)].astype(np.int64)
    if len(p) > 200000: p = p[::len(p) // 200000]
    t = np.arange(len(p)); res = []
    for o in itertools.permutations(range(3)): res.append((abs(np.corrcoef(rank(key(p, o)), t)[0, 1]), "".join("rgb"[c] for c in o)))
    lin = max((abs(np.corrcoef(rank(p @ np.eye(3, dtype=int)[c]), t)[0, 1]), "rgb"[c]) for c in range(3))
    print(f"{os.path.basename(f):18s}", " ".join(f"{b}:{a:.4f}" for a, b in sorted(res, reverse=True)[:3]), "| best single channel %s:%.3f" % lin[::-1])
