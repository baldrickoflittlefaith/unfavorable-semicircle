"""LOCUS for the 3D viewer: its eight copies, the three mirrors, one piece by video, 64 small cubes close up, and the order of the points.
nice python3 -B analysis/locus-page/models.py FOLDER_WITH_w.npz    (made by check.py); then viewer/clouds.py
Only a share of the points is saved, to keep the files small. The light and shade are ours; the places are the video's."""
import sys, numpy as np; sys.path[:0] = ["tools", "analysis/point-order"]
from model import *; from scipy import ndimage as N
from faces import CUBE, WAY, frame, orient
O = "analysis/locus-page/"; Z = np.load(sys.argv[1] + "/w.npz"); S, Q, c, M = Z["S"], Z["Q"], Z["c"], Z["M"]; rng = np.random.default_rng(0)
hexes = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float); good = ~np.isnan(S[:, 0]); step = 2.
def surface(X):
    """which points lie on the outside, and the shade of each: lighter where the outside faces up, left and forward"""
    lo = X.min(0) - 12; i = np.floor((X - lo) / step).astype(int); m = i.max(0) + 7; D = N.gaussian_filter(np.histogramdd(i, m, [(0, k) for k in m])[0], 1.1)
    full = N.binary_fill_holes(D > .35); core = N.binary_erosion(full, iterations=4); G = np.stack(np.gradient(N.gaussian_filter(full.astype(float), 1.3)), -1); t = tuple(i.T); n = -G[t]; n /= np.linalg.norm(n, axis=1)[:, None] + 1e-6
    return full[t] & ~core[t], .3 + .8 * ((n @ np.array([-.45, .65, .6])) * .5 + .5).clip(0, 1) ** 1.6
def part(name, X, col, k=5500, hidden=False, size=2.6):
    on, sh = surface(X); w = rng.permutation(np.flatnonzero(on))[:k]; return points(name, X[w], tints=hexes(col) * sh[w][:, None], size=size, hidden=hidden)
A = S[good]; COL = ["#338ced", "#e76624", "#2fbf8a", "#e0b13c", "#a78bfa", "#f06a8a", "#35c3d6", "#d8d8d4"]
copies = [A @ M[k][:3] + M[k][3] for k in range(8)]
save(O + "locus-copies.model.json", "LOCUS, its eight copies", [part(f"LOCUS {2 * k} and {2 * k + 1}", X, COL[k]) for k, X in enumerate(copies)])
# the mirrors, turned so that they stand straight: across = mirror 1, up = mirror 3, near = mirror 2
R = Q[[0, 2, 1]]; R[2] *= np.sign(np.linalg.det(R)); up = lambda X: (X - c) @ R.T + 127.5
def sheet(a, h=112):
    b, d = [i for i in range(3) if i != a]; v = []
    for t in np.linspace(-h, h, 9):
        for s, r in ((b, d), (d, b)): p = np.zeros((2, 3)); p[:, s] = t; p[0, r], p[1, r] = -h, h; v += [*p]
    return np.array(v) + 127.5
U = [up(X) for X in copies]; g = lambda i, name, col, hid=True: part(name, np.concatenate([U[k] for k in i]), col, 5000 * len(i), hid)
save(O + "locus-mirrors.model.json", "LOCUS, built with three mirrors", [g([0], "Copy 1", COL[0], False), lines("Mirror 1", sheet(0), "#8d8d92"), g([1], "Copy 2", COL[1], False), lines("Mirror 2", sheet(2), "#8d8d92", hidden=True), g([2, 3], "Copies 3 and 4", COL[2]), lines("Mirror 3", sheet(1), "#8d8d92", hidden=True), g([4, 5, 6, 7], "Copies 5 to 8", COL[4])], box=False)
# one piece, by video, as posted, 1.6 times as large and in the middle
half = np.arange(len(S)) < len(S) // 2; on, sh = surface(A); h = half[good]; B = (A - .5 * (np.percentile(A, .1, 0) + np.percentile(A, 99.9, 0))) * 1.6 + 127.5; inside = ((B > 0) & (B < 255)).all(1)
save(O + "locus-piece.model.json", "LOCUS, one piece", [points(n, B[w], tints=hexes(col) * sh[w][:, None], size=2.2) for n, col, m in (("LOCUS 0", COL[0], h), ("LOCUS 1", COL[3], ~h)) for w in [rng.permutation(np.flatnonzero(m & inside & on))[:22000]]], box=False)
# a block of 4 x 4 x 4 small cubes, turned straight. work/U.npy counts places in cubes, with a clump at every whole number
u = np.load("analysis/locus-grid/work/U.npy"); u = u[~np.isnan(u[:, 0])]; n = 4; lo = np.floor(u.min(0)).astype(int); H = np.histogramdd(u, [np.arange(a, b + 2) - .5 for a, b in zip(lo, np.ceil(u.max(0)).astype(int))])[0]
o = lo + np.unravel_index((N.uniform_filter(H, n, origin=-(n // 2), mode="constant")).argmax(), H.shape)
w = u[((u > o - .5) & (u < o + n - .5)).all(1)]; print("block of", n, "cubes a side at", o, "points", len(w)); k = np.round(w - o).astype(int); P = (w - o + .5) / n * 215 + 20
even = k.sum(1) % 2 == 0; e = np.linspace(20, 235, n + 1); L = [p for a in range(3) for x in e for y in e for t in (20, 235) for p in [np.insert([x, y], a, t)]]
save(O + "locus-clumps.model.json", "LOCUS, 64 of its small cubes", [points("Points", P, tints=np.where(even[:, None], hexes(COL[0]), hexes(COL[3])), size=1), lines("Cubes", np.array(L), "#6c6c74")], box=False)
# the order: the piece in its large cube, cut into eight
q, s = CUBE["locus-piece"]; p = np.load("analysis/locus-grid/work/piece.npy"); p = p[~np.isnan(p[:, 0])]; F = frame("locus-piece"); V = orient((p @ F.T - (np.array(q) - s / 2)) / s, *WAY["locus-piece"]) - .58 / s
print("handedness of the drawing (1 = as posted):", round(float(np.linalg.det(F) * np.prod(WAY["locus-piece"][0]) * np.linalg.det(np.eye(3)[list(WAY["locus-piece"][1])]))))
n_ = len(V); t = np.arange(n_); late = t >= 253950; b = (V >= .5) @ np.array([4, 2, 1]) + 1; e = b[~late]
print("boxes in time order: pairs of early points in the wrong order of boxes:", round(float(np.mean([(x := e[(j := np.sort(rng.integers(0, len(e), (100000, 2)), 1))[:, 0]] > e[j[:, 1]]).mean()])), 4), "(0.5 = no order)")
print("middle place of each box's points, share of the way:", [round(float(np.median(t[~late][e == k]) / n_), 3) for k in range(1, 9)], "| points", np.bincount(e)[1:].tolist()); near = lambda X: float((np.abs(X - .5).min(1) * s < 1.5).mean())
print("last", late.sum(), "points, share", round(late.mean(), 4), "| within 1.5 levels of a middle cut: %.3f | of the others: %.3f" % (near(V[late]), near(V[~late])))
X = V * 215 + 20; seq = ["#8f5ad6", "#6a78e0", "#3f97dc", "#2fb5b5", "#37bf7a", "#8fc93f", "#d9c132", "#f0952e"]; ce = np.linspace(20, 235, 3); L = np.array([v for a in range(3) for x in ce for y_ in ce for t_ in (20, 235) for v in [np.insert([x, y_], a, t_)]])
on, sh = surface(p); PR = [points(f"{k} " + "purple indigo blue teal green lime yellow orange".split()[k - 1], X[w], tints=hexes(seq[k - 1]) * sh[w][:, None], size=2.2) for k in range(1, 9) for w in [rng.permutation(np.flatnonzero((b == k) & ~late & on))[:5000]]]
save(O + "locus-order.model.json", "LOCUS, the order of its points", PR + [points("The last 3%", X[late], "#ffffff", size=2, hidden=True), lines("The cuts", L, "#8d8d92")], box=False)
