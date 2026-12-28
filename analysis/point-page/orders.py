"""Fairer test of the four other orders at depth 5: each gets its own turn, middle and size, fitted as parents.py fits Remesh's. Also POINT's larger faces reversed and shuffled.
nice PYTHON -B analysis/point-page/orders.py > analysis/point-page/orders.txt"""
import sys, warnings, numpy as np; warnings.simplefilter("ignore"); sys.path[:0] = ["analysis/remesh-order", "analysis/point-source"]; import rule; from faces import load; from scipy.spatial.transform import Rotation as Ro
Z = np.load("analysis/point-page/recovered.npz"); X = load(); G = X[:len(X) // 96 * 96].reshape(-1, 16, 6, 3)[:, :, [0, 1, 2, 4]]; g = np.flatnonzero(np.isfinite(G).all((1, 2, 3))); M = G[g].mean((1, 2)); half = g // 50 % 2; tr, te = np.flatnonzero(half == 0), np.flatnonzero(half == 1)
put = lambda P, R, c, L: ((P - c) @ R / L + .5) * 32; share = lambda P, T, tol, wt=0: rule.chain(P, T, tol, wt, 0)[1] / len(P)
def fit(A, how):
    T, best = rule.rule(how, 5), None
    for st in range(3):
        r = np.random.default_rng(st); R, c, L = Z["R"], Z["c"], float(Z["L"]) * (.98, 1, 1.02)[st]; f = lambda R, c, L: share(put(A[tr], R, c, L), T, 1., 1); v = f(R, c, L); s = 1.
        for k in range(600):
            x = R @ Ro.from_rotvec(r.normal(0, .015 * s, 3) * (r.random(3) < .6)).as_matrix(), c + r.normal(0, 1.5 * s, 3) * (r.random(3) < .6), L * np.exp(r.normal(0, .01 * s) * (r.random() < .6)); u = f(*x)
            if u > v: v = u; R, c, L = x; s = min(s * 1.3, 2)
            else: s = max(s * .97, .01)
        if best is None or v > best[0]: best = v, R, c, L
    return 100 * (1 - share(put(A[te], *best[1:]), T, .75)), 100 * (1 - share(put(A[te], Z["R"], Z["c"], float(Z["L"])), T, .75))
print("larger faces not used in the fit that do not lie within 0.75 box of an edge in rising order, %: own fit / in Remesh's position")
for n, A, how in [(h, M, h) for h in ("remesh", "planes 021", "planes 210", "planes 102", "planes 120", "planes 201", "morton", "sweep")] + [("remesh, list reversed", M[::-1], "remesh"), ("remesh, list shuffled", M[np.random.default_rng(0).permutation(len(M))], "remesh")]: a, b = fit(A, how); print(f"   {n:24s} {a:6.2f} {b:6.2f}", flush=True)
