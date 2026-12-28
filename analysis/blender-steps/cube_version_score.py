"""V1, the comparison.   nice PYTHON -B analysis/blender-steps/cube_version_score.py WORK > analysis/blender-steps/cube_version.txt"""
import sys, numpy as np
S = sys.argv[1]; Y = np.load(S + "/parts.npz")["half"].mean(2); H = Y.mean(0); nz = np.sqrt(Y.var(0, ddof=1).sum(-1).mean() / len(Y)); Z = np.load(S + "/cubes.npz"); print(f"noise of a place, three directions: {nz:.3f} levels"); res = []
for k in Z.files:
    M = Z[k].mean(1)
    if len(M) != len(H): print(k, len(M), "faces, not compared"); continue
    a, b = H - H.mean(0), M - M.mean(0); u, s, v = np.linalg.svd(b.T @ a); g = np.array([1, 1, np.sign(np.linalg.det(u @ v))]); R = u * g @ v; sc = (s * g).sum() / (b ** 2).sum(); d = ((b @ R * sc - a) ** 2).sum(1); t = lambda x: float(np.sqrt(x.mean())); u8 = [round(t(d[i * 416:i * 416 + 416]), 2) for i in range(8)]; res.append((t(d), k, t(d[:1664]), t(d[1664:]), sc, u8))
for r in sorted(res): print(f"{r[1]}: miss {r[0]:.3f} levels = {r[0] / nz:.2f} x noise; true misfit squared {r[0] ** 2 - nz ** 2:.3f} (units 1-4 {r[2] ** 2 - nz ** 2:.3f}, 5-8 {r[3] ** 2 - nz ** 2:.3f}); scale {r[4]:.3f}; units {r[5]}")
key = lambda q: [tuple(np.round(x, 4)) for x in q[:192].mean(1)]
for h in ("x-", "x+", "y-", "y+", "z-", "z+"): a, b = key(Z["2.77|" + h]), key(Z["2.78|" + h]); print("half", h, ": same 192 faces", set(a) == set(b), "; at the same place in both lists", sum(x == y for x, y in zip(a, b)), "of 192")
