"""Q5 of CHECKS.txt. PYTHON -B analysis/harvest-bands/others.py"""
import sys; sys.path.insert(0, "analysis/harvest-bands")
import itertools, numpy as np; from squares import pixels
p = pixels(); f = p[38:138, 34:152]; rng = np.random.default_rng(1); m = np.median(f, 1); T = np.array([sum(((k >> b) & 1) << (3 * b) for b in range(4)) for k in range(16)])
print("rows of the rectangle, red green blue:", m[::3].astype(int).tolist())
K = []
for s in range(200, 321, 20):
    for o in itertools.product(range(-40, 1, 10), repeat=3):
        v = np.clip(((m - o) / s * 16).astype(int), 0, 15)
        for fl in itertools.product((0, 1), repeat=3):
            w = np.where(fl, 15 - v, v)
            for a in itertools.permutations(range(3)): K.append(4 * T[w[:, a[0]]] + 2 * T[w[:, a[1]]] + T[w[:, a[2]]])
K = np.array(K, np.int32); real = (np.diff(K, axis=1) < 0).sum(1).min(); c = [(np.diff(K[:, rng.permutation(100)], axis=1) < 0).sum(1).min() for _ in range(200)]
print("KEYS (cube steps coarsened to 10 and 20, for time): %d falls in 99 pairs; shuffled: fewest %d, middle %d" % (real, min(c), np.median(c)))
J = np.array([(r, k) for r in range(100) for k in range(3, 115) if f[r, k].max() < 215 and np.abs(f[r, k] - f[r, k - 1]).max() >= 6 and np.abs(f[r, k:k + 3].mean(0) - f[r, k - 3:k].mean(0)).max() >= 6]); print(len(J), "jumps")
def best(j): return max((np.bincount((j[:, 1] + w * j[:, 0]) % m, minlength=m).max() - len(j) / m) / np.sqrt(len(j) / m * (1 - 1 / m)) for m in (3, 4, 6) for w in range(m))
ctl = [best(np.c_[J[:, 0], J[:, 1] + rng.integers(0, 12, 100)[J[:, 0]]]) for _ in range(2000)]; print("INSIDE: fullest place %.1f deviations over even; trials: 99%% under %.1f, highest %.1f" % (best(J), np.percentile(ctl, 99), max(ctl)))
L = p[699]; lit = np.flatnonzero(L.max(1) > 30); g = [L[i] for i in np.array_split(lit, 8)]; print("row 700, lit pixels %d; mean colour in 8 parts:" % len(lit), [x.mean(0).round(0).astype(int).tolist() for x in g])
