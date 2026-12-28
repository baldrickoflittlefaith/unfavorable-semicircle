"""octree.py : see CHECKS.txt. From the project folder: python3 -B analysis/harvest-bands/octree.py"""
import numpy as np
raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); p = raw[:, [c for c in range(750) if c % 15 != 8]].astype(int)
m = np.median(p[629:699], 1); A = m[:45, :2]; C = m[46:, :2]      # rows 630-674, 676-699
O = np.arange(-12, 6, 1.0); S = np.arange(110, 150, 1.0); LV = 5
def key(v, o, s): return np.clip(((v-o)/s*2**LV).astype(int), 0, 2**LV-1)
def spread(k): r = np.zeros_like(k)
for_bits = [sum(((k >> b) & 1) << (2*b) for b in range(LV)) for k in range(2**LV)]; T = np.array(for_bits)
X = {}
def tables(order):
    out = []
    for s in S:
        for ox in O:
            for oy in O:
                f = [2*T[key(L[:, 0], ox, s)]+T[key(L[:, 1], oy, s)] if order == 0 else T[key(L[:, 0], ox, s)]+2*T[key(L[:, 1], oy, s)] for L in (A, C)]; out.append(np.concatenate(f))
    return np.array(out)
def falls(K, ia, ic): return (np.diff(K[:, ia], axis=1) < 0).sum(1)+(np.diff(K[:, len(A)+ic], axis=1) < 0).sum(1)
rng = np.random.default_rng(1); ia, ic = np.arange(len(A)), np.arange(len(C)); G = [(ox, oy, s) for s in S for ox in O for oy in O]
for name, order in (("red before green", 0), ("green before red", 1)):
    K = tables(order); f = falls(K, ia, ic); c = [falls(K, rng.permutation(ia), rng.permutation(ic)).min() for _ in range(500)]
    print("%s: %d falls in %d pairs at the best square (origin %.0f, %.0f, side %.0f; %d squares as good); shuffled: fewest %d, middle %d" % (name, f.min(), len(A)+len(C)-2, *G[int(f.argmin())], (f == f.min()).sum(), min(c), np.median(c)))
