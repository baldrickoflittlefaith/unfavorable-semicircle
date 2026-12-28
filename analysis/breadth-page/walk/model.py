"""The shape of BREADTH with the quarter towards the reader left out, for the 3D viewer. From the project folder: nice PYTHON -B analysis/breadth-page/walk/model.py, then viewer/clouds.py
Balls: the different colours of the frames after the last replaced hue. Discs: colours of the first 258,609 frames that lie outside the inner ball and within 2 levels of a plane of two equal colours. Colours and shading are ours."""
import sys; sys.path.insert(0, "tools"); import numpy as np; from model import points, save
r = lambda v: np.fromfile(f"viewer/composites/series/breadth-{v}.rgb", np.uint8).reshape(-1, 3).astype(float); A, B = r(0), r(1); m = np.array([111.2, 107., 109.]); N = 258609; rng = np.random.default_rng(0)
Q = np.unique(np.concatenate([A[N:], B]), axis=0) - m; F = np.unique(A[:N], axis=0) - m; light = np.array([-.3, .75, .6]); light /= np.linalg.norm(light); hexes = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
D = np.linalg.norm(Q, axis=1); print("clean different colours", len(Q), "| by distance:", np.histogram(D, [0, 32, 68, 100, 200])[0]); parts, cut = [], []
for name, a, b, c, k, size in (("Inner ball", 0, 32, "#f07a35", 30000, 1.6), ("Middle ball", 32, 68, "#f0c24a", 30000, 1.9), ("Outer ball", 68, 100, "#4a9df0", 40000, 2)):
    P = Q[(D >= a) & (D < b)]; P = P[rng.permutation(len(P))[:k]]; front = (P[:, 0] > 0) & (P[:, 2] > 0); n = P / np.linalg.norm(P, axis=1).clip(1)[:, None]; tint = hexes(c) * (.5 + .5 * np.abs(n @ light))[:, None]; print(name, len(P), "in the quarter left out", front.sum())
    parts.append(points(name, P[~front] * 1.35 + 127.5, tints=tint[~front], size=size)); cut.append((P[front], tint[front]))
near = np.abs(np.stack([F[:, 0] - F[:, 1], F[:, 1] - F[:, 2], F[:, 0] - F[:, 2]], 1) - (m[[0, 1, 0]] - m[[1, 2, 2]]) * -1).min(1) / 2 ** .5; far = np.linalg.norm(F, axis=1); w = (near < 2) & (far > 32) & (far < 135); print("discs", w.sum(), "reach", far[w].max().round(1)); X = (F[w] * 1.35 + 127.5); ok = (X >= 0).all(1) & (X <= 255).all(1); print("inside the box", ok.sum())
parts.insert(3, points("Quarter left out", np.concatenate([p for p, _ in cut]) * 1.35 + 127.5, tints=np.concatenate([t for _, t in cut]), size=1.8, hidden=True)); parts.append(points("Discs", X[ok], "#ffffff", size=1.7))
save("analysis/breadth-page/walk/breadth-open.model.json", "BREADTH, opened", parts, box=False)
