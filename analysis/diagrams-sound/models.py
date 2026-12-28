"""Two drawings for the 3D viewer: how a colour becomes a place, and DUAL's points in their eight boxes.
nice python3 -B analysis/diagrams-sound/models.py"""
import sys, numpy as np; sys.path[:0] = ["tools", "analysis/point-order"]
from model import *; from faces import load, frame, orient, CUBE, WAY
B = np.fromfile("viewer/composites/series/breadth-0.rgb", np.uint8).reshape(-1, 3).astype(float)[::20]; T = np.array([(103, 106, 112), (131, 72, 74), (98, 119, 108)], float); r, g, b = T[0]; w = [(0, 0, 0), (r, 0, 0), (r, 0, 0), (r, g, 0), (r, g, 0), (r, g, b)]
save("analysis/diagrams-sound/colour-place.model.json", "How a colour becomes a place", [lines("The way to the first", w, "#e76624"), points("Three frames", T, tints=T + 40, size=7), points("All of BREADTH 0", B, tints=B * .75 + 63, hidden=True)], labels=[((r / 2, 0, 0), "red 103"), ((r, g / 2, 0), "green 106"), ((r, g, b / 2), "blue 112")])
c, s = CUBE["dual"]; U = orient((load("dual") @ frame("dual").T - (np.array(c) - s / 2)) / s, *WAY["dual"]).clip(0, .99999); k = (U >= .5) @ np.array([4, 2, 1]); parts = []
for i in range(8):
    o = np.array([i >> 2 & 1, i >> 1 & 1, i & 1]); X = U[k == i]; X = X[np.random.default_rng(i).permutation(len(X))[:12000]]; parts.append(points(f"{i + 1}", (X * .8 + o * .2) * 255, ["#338ced", "#e76624", "#2fbf8a", "#a78bfa", "#f06a8a", "#e0b13c", "#6fd3e0", "#c9c9c4"][i]))
save("analysis/diagrams-sound/dual-boxes.model.json", "DUAL, its eight boxes pulled apart", parts, labels=[(((np.array([i >> 2 & 1, i >> 1 & 1, i & 1]) * .6 + .2) * 255), str(i + 1), i) for i in range(8)])
