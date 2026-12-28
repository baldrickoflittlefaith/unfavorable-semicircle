"""Is DUAL's object symmetrical, as a face or mask would be?  Mirror its points in many planes and measure how near the mirrored points fall to the object.
python3 -I analysis/dual-face/symmetry.py    Input: viewer/composites/series/dual-*.rgb.  Compared with LOCUS 0 and with JALVINSACH-free random planes of the same object."""
import sys
from pathlib import Path
import numpy as np
rng = np.random.default_rng(3)
def cloud(files): return np.unique(np.concatenate([np.fromfile(f, np.uint8).reshape(-1, 3) for f in files]), axis=0).astype(float)
def field(X, R=12):   # distance from every cell of a half-size grid to the object, up to R cells
    G = np.zeros((160, 160, 160), bool); q = (X / 2 + 16).round().astype(int); G[q[:, 0], q[:, 1], q[:, 2]] = 1; D = np.full(G.shape, R, np.float32); cur = G; D[G] = 0
    for d in range(1, R):
        n = cur.copy()
        for a in range(3): n |= np.roll(cur, 1, a) | np.roll(cur, -1, a)
        D[n & (D == R)] = d; cur = n
    return D
def score(D, X, n, o):
    Y = X - 2 * ((X - o) @ n)[:, None] * n; q = (Y / 2 + 16).round().astype(int); ok = ((q >= 0) & (q < 160)).all(1)
    return (D[q[ok, 0], q[ok, 1], q[ok, 2]].sum() + 12 * (~ok).sum()) * 2 / len(X)
def search(name, X):
    X = X[rng.permutation(len(X))]; D = field(X); s = X[:3000]; m = X.mean(0); i = np.arange(1500) + .5; z = 1 - i / 1500; t = np.pi * (1 + 5 ** .5) * i
    N = np.stack([np.sqrt(1 - z * z) * np.cos(t), np.sqrt(1 - z * z) * np.sin(t), z], 1); best = np.array([min(score(D, s, n, m + n * d) for d in (-12, -6, 0, 6, 12)) for n in N])
    o = np.argsort(best); n = N[o[0]]; e = best[o[0]]; off = 0
    for step in (.08, .03, .01):
        for _ in range(150):
            n2 = n + rng.normal(0, step, 3); n2 /= np.linalg.norm(n2); d2 = off + rng.normal(0, step * 60); v = score(D, s, n2, m + n2 * d2)
            if v < e: n, e, off = n2, v, d2
    print(f"{name}: {len(X)} points. Mean miss after mirroring: best plane {e:.2f} levels, typical plane {np.median(best):.2f}, lowest 1% of planes {np.quantile(best, .01):.2f}; normal {n.round(3)}, offset {off:.1f}")
    return n, off, m
D = Path("viewer/composites/series"); n, off, m = search("DUAL", cloud(sorted(D.glob("dual-*.rgb"))))
search("LOCUS 0", cloud([D / "locus-0.rgb"])); search("FEND 10", cloud([D / "fend-10.rgb"]))
