"""Test 13 of CHECKS.txt.   WORK=... nice PYTHON -B analysis/diagonal-mesh/halves.py"""
import sys, os, numpy as np; sys.path.insert(0, "analysis/diagonal-order"); from data import load, runs; from halving import search, wrong
T = load("diagonal"); r = np.random.default_rng(4); F = 2600
def mat(q): w, x, y, z = q / np.linalg.norm(q); return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
for n, X, m in (("short pass, 0 to 2,599", T[:F], 64), ("long pass, 2,600 on", T[F:], 256)):
    for k in range(4):
        Y = X if k == 0 else runs(X, m, r); f, q, s, mir, fl = search(Y.mean(1)); R = mat(q); R[0] *= -1 if mir else 1; print(n if k == 0 else f"   runs of {m} shuffled, {k}", f"| wrong {f:.3f}, cube {s:.3f} times the extent, mirrored {mir}; its axes in red, green, blue: {R.round(3).tolist()} | along the colour axes {fl[0]:.3f}", flush=True)
