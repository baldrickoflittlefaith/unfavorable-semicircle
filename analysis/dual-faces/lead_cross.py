"""Second check without Blender. Remesh makes one square wherever a surface crosses a line of its grid (the edge of a small cube). Here chart 3 is taken as two triangles for each of its 99 x 99 squares, and the crossings with all grid lines are
counted by plain geometry, box by box: a list of places that owes nothing to the order in FEND. Grid: 2^depth small cubes along a side, side = longest side of the chart / 0.9, set round its middle.
  python lead_cross.py chart3.npy WORK (folder with fend-N-webm.npy)"""
import sys, numpy as np; sys.path.insert(0, "analysis/dual-faces"); from points import fend
P = np.load(sys.argv[1]).astype(float); T = np.concatenate([np.stack([P[:-1, :-1], P[1:, :-1], P[1:, 1:]], 2).reshape(-1, 3, 3), np.stack([P[1:, 1:], P[:-1, 1:], P[:-1, :-1]], 2).reshape(-1, 3, 3)])
lo, hi = P.reshape(-1, 3).min(0), P.reshape(-1, 3).max(0); mid = (lo + hi) / 2; side = (hi - lo).max() / .9; org = mid - side / 2
def cross(depth):
    h = side / 2 ** depth; out = []
    for ax in range(3):
        a, b = [i for i in range(3) if i != ax]; G = (T - org) / h + 1e-7 * np.array([1.3, 2.1, .7])
        for t in G:
            u0, u1 = np.ceil(t[:, a].min()), np.floor(t[:, a].max()); v0, v1 = np.ceil(t[:, b].min()), np.floor(t[:, b].max())
            if u1 < u0 or v1 < v0: continue
            U, V = np.meshgrid(np.arange(u0, u1 + 1), np.arange(v0, v1 + 1)); U = U.ravel(); V = V.ravel(); A, B, C = t[:, [a, b]]; d = (B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1])
            if abs(d) < 1e-9: continue
            p = ((B[0] - U) * (C[1] - V) - (C[0] - U) * (B[1] - V)) / d; q = ((C[0] - U) * (A[1] - V) - (A[0] - U) * (C[1] - V)) / d; r = 1 - p - q; k = (p >= 0) & (q >= 0) & (r >= 0)
            if k.any(): X = np.zeros((k.sum(), 3)); X[:, a] = U[k]; X[:, b] = V[k]; X[:, ax] = p[k] * A_(t, ax, 0) + q[k] * A_(t, ax, 1) + r[k] * A_(t, ax, 2); out.append(X * h + org)
    return np.concatenate(out)
def A_(t, ax, i): return t[i, ax]
F = fend(sys.argv[2])[2 + 3 * 29403:]; F = F[:len(F) // 3 * 3].reshape(-1, 3, 3).mean(1); print("FEND after the charts:", len(F), "groups of three")
def box(X, n): return np.clip(((X - org) / side * 2 ** n).astype(int), 0, 2 ** n - 1) @ [1, 2 ** n, 4 ** n]
five = [0b000, 0b100, 0b010, 0b110, 0b001]; names = ["left top dark", "left top light", "left bottom dark", "left bottom light", "right top dark"]
f = np.bincount(box(F, 1), minlength=8)
for depth in (7, 8, 9):
    X = cross(depth); c = np.bincount(box(X, 1), minlength=8); print("depth %d: %d crossings in all | five boxes:" % (depth, len(X)), ", ".join("%s %d (FEND %d)" % (n, c[k], f[k]) for n, k in zip(names, five)), "| ratio %.3f" % (f[five].sum() / c[five].sum()))
    if depth == 8: Y = X
# finer: 16 x 16 x 16 small boxes inside the five. The rival: points spread evenly over the same surface, by area
n1 = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); area = np.linalg.norm(n1, axis=1) / 2; rng = np.random.default_rng(0); t = T[rng.choice(len(T), 2000000, p=area / area.sum())]; w = rng.random((len(t), 2)); w[w.sum(1) > 1] = 1 - w[w.sum(1) > 1]; R = t[:, 0] + w[:, :1] * (t[:, 1] - t[:, 0]) + w[:, 1:] * (t[:, 2] - t[:, 0])
flat = rng.random((2000000, 1)); g = lambda X: np.bincount(box(X, 4)[np.isin(box(X, 1), five)], minlength=4096).astype(float); a = g(F); use = (g(Y) + a) > 20
for name, Z in (("crossings, depth 8", g(Y)), ("OURS: even by area", g(R) * a.sum() / g(R).sum())): print("%-22s in %d small boxes: likeness %.3f, typical miss %.1f%% of the box" % (name, use.sum(), np.corrcoef(a[use], Z[use])[0, 1], 100 * np.median(np.abs(a[use] - Z[use] * a.sum() / Z.sum()) / a[use].clip(1))))
