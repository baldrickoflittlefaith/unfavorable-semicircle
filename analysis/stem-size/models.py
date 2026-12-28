"""An older drawing script for the 3D viewer: STEM's parts, its first three rounds, and its large squares. Replaced on 23 December 2026 by analysis/stem-page/draw.py, which keeps the name stem-parts. The files it wrote were taken away; do not run it beside the newer one.
nice python3 -B analysis/stem-size/models.py FOLDER_WITH_points.npy    (made by solid.py)"""
import sys, numpy as np; sys.path[:0] = ["tools", "analysis/stem-size"]
from model import *; from widths import *
G = np.load(sys.argv[1] + "/points.npy"); S = dict(A=(11230, 13260), B=(13440, 15540), C=(15600, 16880), D=(17060, 19110), E=(19200, 21380), F=(23600, 25680)); C = dict(A="#338ced", B="#e76624", C="#2fbf8a", D="#a78bfa", E="#f06a8a", F="#e0b13c")
rest = np.ones(len(G), bool)
for a, b in S.values(): rest[a:b] = False
m = np.median(G, 0); X = ((G - m) * 6.5 + 128).clip(0, 255); names = dict(A="Small disc", B="Disc 2", C="Disc 3", D="Disc 4", E="Disc 5", F="Large disc")
save("analysis/stem-size/stem-parts.model.json", "STEM, its parts", [points(names[k], X[a:b], C[k]) for k, (a, b) in S.items()] + [points("Ball and lump", X[rest], "#8d8d92", size=.6)])
Q = unrepeat(load("stem")).astype(float); V = Q[:len(Q) // 5 * 5].reshape(-1, 5, 3)[:, 2:].mean(1); R = 49032; hexes = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]
T = np.full((len(G), 3), 119.); [T.__setitem__(slice(a, b), hexes(C[k])) for k, (a, b) in S.items()]
rounds = [V[7 + i * R:(i + 1) * R] for i in range(3)]; save("analysis/stem-size/stem-rounds.model.json", "STEM, three rounds as they are in the video", [points(f"Round {i + 1}", P, tints=T[:len(P)], hidden=i > 0) for i, P in enumerate(rounds)])
P = np.fromfile("viewer/composites/one-offs/stem.rgb", np.uint8).reshape(-1, 3).astype(float)[:42].reshape(7, 6, 3)[:, [0, 1, 2, 4]]
parts = []
for i, q in enumerate(P): t = q.mean(0) / q.mean(0).max() * 200 + 55; parts += [lines(f"Square {i + 1}", loop(q), "#f3f3f1")]
save("analysis/stem-size/stem-squares.model.json", "STEM, its first seven squares", parts + [points("Corners", P.reshape(-1, 3), tints=P.reshape(-1, 3), size=3)], labels=[(P[3, k], str(k + 1), 3) for k in range(4)])
