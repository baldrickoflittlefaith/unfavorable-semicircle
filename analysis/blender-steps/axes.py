"""Directions of the ball's and lump's Remesh boxes against the half cube and the discs; faces of the last stretch by cut.   nice PYTHON -B analysis/blender-steps/axes.py WORK > analysis/blender-steps/axes.txt"""
import sys; sys.path.insert(0, "analysis/blender-steps"); from tree import *
S = sys.argv[1]; Z = np.load(S + "/parts.npz"); T = np.load(S + "/treefit.npz"); np.set_printoptions(precision=2, suppress=True, linewidth=170)
H = Z["half"].mean((0, 2)); M = np.load(S + "/gen.npz")["H1.41"].mean(1); a = H - H.mean(0); b = M - M.mean(0); u, s, v = np.linalg.svd(b.T @ a); RH = (u @ v).T; print("half cube: own axes x y z in colours (columns)\n", RH, "scale", round(float(s.sum() / (b ** 2).sum()), 3), "middle of the whole cube", H.mean(0) - RH @ M.mean(0) * s.sum() / (b ** 2).sum())
Nn = {d: np.linalg.svd(Z[d].mean((0, 2)) - Z[d].mean((0, 1, 2)), full_matrices=False)[2][2] for d in ("d0", "d1", "d2", "d3", "d4", "d5", "d6", "d7")}
ang = lambda A, B: np.degrees(np.arccos(np.clip(np.abs(A.T @ B), 0, 1)))
for nm in ("rest", "lump"):
    R, c, L = T[nm + "R"], T[nm + "c"], T[nm + "L"]; print({"rest": "BALL"}.get(nm, nm), "box axes in colours (columns)\n", R, "sides", L.round(1), "middle", c); print("  angles, box axes (rows) with the half cube's axes (columns)\n", ang(R, RH)); print("  angles with the discs' normals", {d: ang(R, n[:, None])[:, 0].round(0).tolist() for d, n in Nn.items()})
    m = Z[nm].mean((0, 2)); q = (m - c) @ R; v, e = path(q, SG); t = q[len(q) - e[8]:]; best = (1e9,)
    p = np.minimum(t ** 2 / SG ** 2, 9); k = np.r_[np.zeros((1, 3)), np.cumsum(p, 0)]; n = len(t)
    for i in range(0, n, 5):
        for j in range(i, n, 5):
            z = k[i, 0] + k[j, 1] - k[i, 1] + k[n, 2] - k[j, 2]
            if z < best[0]: best = (z, i, j)
    i, j = best[1:]; w = np.array([i, j - i, n - j]); print("  faces of the last stretch on the cuts across axis 0, 1, 2:", w.tolist(), "cost a face", round(best[0] / n, 2), "; any other order of the cuts:", [round(min(k[i, o[0]] + k[j, o[1]] - k[i, o[1]] + k[n, o[2]] - k[j, o[2]] for i in range(0, n, 20) for j in range(i, n, 20)) / n, 2) for o in itertools.permutations(range(3))])
