"""Weights and settings from the practice body.   WORK=... PYTHON -B practice.py > practice.txt     from the project folder; writes WORK/weights.npz"""
import sys, time; sys.path.insert(0, "analysis/diagonal-faces"); from path import *; from lists import neighbors, color
z = np.load(f"{W}/practice-cut.npz"); X = load("practice"); n = len(X); F = len(z["L"]); T = z["T"][:n]; true = np.load(f"{W}/practice-true.npy")[:n - F]; s = starts(true, F)
def sides(A, B): return np.abs(A - B)                                            # pairs of points: readings of one point, or not
def tables(X, T, r):
    d = {}; [d.__setitem__((t[i], t[(i + 1) % 3]), (k, i)) for k, t in enumerate(T.tolist()) for i in range(3)]; H = np.ones((4, 3, NB)); G = np.ones((4, 3, NB))
    def add(M, a, b, c, e): k = kind((np.abs(a - b) @ [2, 1, 1] + np.abs(c - e) @ [2, 1, 1]) / 2); [M.__setitem__((k, q, min(NB - 1, int(abs(u[q] - v[q]) * 4 + .5))), M[k, q, min(NB - 1, int(abs(u[q] - v[q]) * 4 + .5))] + 1) for u, v in ((a, c), (b, e)) for q in range(3)]
    f = np.concatenate([np.arange(F), true])
    for k, t in enumerate(T.tolist()):
        for i in range(3):
            y = d.get((t[(i + 1) % 3], t[i]))
            if y and f[y[0]] == f[k]: add(H, X[k, i], X[k, (i + 1) % 3], X[y[0], (y[1] + 1) % 3], X[y[0], y[1]])
            m = int(np.clip(k + r.integers(-12, 13), 0, n - 1)); j = r.integers(3)
            if m != k and (T[m, (j + 1) % 3], T[m, j]) != (t[i], t[(i + 1) % 3]): add(G, X[k, i], X[k, (i + 1) % 3], X[m, (j + 1) % 3], X[m, j])
    return np.log(H / H.sum(2, keepdims=True)) - np.log(G / G.sum(2, keepdims=True))
TB = tables(X, T, np.random.default_rng(0)).astype(np.float32); np.set_printoptions(precision=1, suppress=True, linewidth=200); print("weights by difference (steps of 0.25 levels), length class 1 to 4\nY", TB[:, 0], "\nU", TB[:, 1], "\nV", TB[:, 2])
for free in (-8., -4., -2., 0., 2.):
    t0 = time.time(); t, o = run(X, F, (TB, free, 0.)); l = np.diff(o); L = np.diff(s); print(f"no shared side = {free}: sum {t:.0f}; faces right {right(o, s):.3f}; true starts {(o == s).mean():.3f}; number of corners right {(l == L).mean():.3f}; triangles with the right face {(np.repeat(np.arange(F), l) == true).mean():.3f}; {time.time() - t0:.0f} s", flush=True)
g = np.array([max([link(X[f], X[F + j], TB, -8.) for j in range(s[f], s[f + 1])], default=np.nan) for f in range(F)]); lead = float(np.nanmean(g)); print(f"mean weight of a true lead's best side {lead:.2f}"); np.savez(f"{W}/weights.npz", TB=TB, free=-8., lead=lead)
