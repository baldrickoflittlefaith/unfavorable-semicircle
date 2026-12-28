"""LOCUS: do the eight copies come in the order, and with the corners, that Blender's Mirror gives with X, Y and Z switched on? Marks in CHECKS.txt; own code, the claim is mnat's (25 December 2026).
From MOD_mirror.c of 2.78, read as text: the whole list is doubled about X, the result about Y, that about Z; a mirrored face keeps its first corner and runs the other way: 1 2 3 4 becomes 1 4 3 2.
Order predicted: none, X, Y, XY, Z, XZ, YZ, XYZ. Colours sent for a face: 1 2 3 3 4 1; so in odd copies places 2 and 5 are exchanged and the others stay.   Run: python3 locus_mirror.py"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import pathlib, itertools, numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[3]; L = 262050
def copy(k):
    x = np.concatenate([np.fromfile(ROOT / f"viewer/composites/series/locus-{2 * k + j}.rgb", np.uint8).reshape(-1, 3)[1:] if len(np.fromfile(ROOT / f"viewer/composites/series/locus-{2 * k + j}.rgb", np.uint8)) // 3 == 786151 else np.fromfile(ROOT / f"viewer/composites/series/locus-{2 * k + j}.rgb", np.uint8).reshape(-1, 3)[:786150] for j in (0, 1)])
    x = x[:L * 6].reshape(-1, 6, 3).astype(np.float32); x[(x.sum(2) < 12).any(1)] = np.nan; return x
A = [copy(k) for k in range(8)]; m = [a.mean(1) for a in A]; T = []
for k in range(8):
    ok = np.isfinite(m[0]).all(1) & np.isfinite(m[k]).all(1); p, q = m[0][ok].astype(float), m[k][ok].astype(float); H = (p - p.mean(0)).T @ (q - q.mean(0)); U, S, W = np.linalg.svd(H); T.append((U @ W).T)
g = ROOT / "analysis/locus-grid/work/G.npy"; G = np.load(g); G = G / np.linalg.norm(G, axis=1)[:, None]; u, _, v = np.linalg.svd(G); X = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]]) @ u @ v      # X, Y, Z of Remesh's cube, from analysis/remesh-order/data.py
print("X, Y, Z of the Remesh cube that fits the order of the squares, in red, green, blue:\n", X.round(3))
pred = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1)]; seen = []
for k in range(8):
    D = X @ T[k] @ X.T; seen.append(tuple(int(round((1 - D[i, i]) / 2)) for i in range(3))); print("copy", k + 1, "the turn or reflection from copy 1, along X, Y, Z:", np.diag(D).round(3), " largest other entry %.3f" % np.abs(D - np.diag(np.diag(D))).max(), " mirrors", "".join(c for c, s in zip("XYZ", seen[-1]) if s) or "none")
print("order as predicted by Mirror X, Y, Z:", seen == pred)
print("\ncorners: which place of copy 1 goes with each of the six places; product of the deviations from the middle of the square, square levels, averaged over the squares")
best = {}
for k in range(1, 8):
    d0 = (A[0] - m[0][:, None]) @ T[k].T.astype(np.float32); d = A[k] - m[k][:, None]; M = np.nanmean(np.einsum("nic,njc->nij", d, d0), 0); odd = sum(pred[k]) % 2
    s = {n: float(np.mean([M[i, p[i]] for i in range(6)])) for n, p in (("same", (0, 1, 2, 3, 4, 5)), ("1 4 3 2", (0, 4, 2, 3, 1, 5)), ("4 3 2 1", (4, 2, 1, 1, 0, 4)), ("3 2 1 4", (2, 1, 0, 5, 4, 3)), ("2 1 4 3", (1, 0, 4, 4, 2, 1)))}
    print("  copy", k + 1, "odd " if odd else "even", {a: round(b, 3) for a, b in s.items()}, " best:", max(s, key=s.get))
