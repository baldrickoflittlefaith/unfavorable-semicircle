"""Figures on STEM's page that no other script prints: how often frames of a group are equal, how small the squares are, and how far the blocks of the half cube lie apart.
python3 -B analysis/stem-page/v2/checks.py > analysis/stem-page/v2/checks.txt      from the project folder; needs numpy. Reads viewer/composites/one-offs/stem.rgb, the mean colour of each frame."""
import numpy as np
P = np.fromfile("viewer/composites/one-offs/stem.rgb", np.uint8).reshape(-1, 3).astype(float); n = len(P) // 6; g = P[:n * 6].reshape(n, 6, 3)
print(len(P), "frames,", n, "whole groups of six,", len(P) / 30, "seconds at 30 a second")
same = (g[:, 1:] == g[:, :-1]).all(2); print("neighbouring frames of a group exactly equal, places 1-2 2-3 3-4 4-5 5-6:", same.mean(0).round(3))
b = same[: n // 1000 * 1000].reshape(-1, 1000, 5).mean(1); print("stretches of 1,000 groups in which places 3-4 are the most often equal:", int((b.argmax(1) == 2).sum()), "of", len(b))
c = np.stack([(g[:, 0] + g[:, 5]) / 2, g[:, 1], (g[:, 2] + g[:, 3]) / 2, g[:, 4]], 1); d = np.linalg.norm(c - c.mean(1, keepdims=True), axis=2)[7:]
print("later groups whose four corners all lie less than one level from their middle: %.3f; corners that do: %.3f; middle distance %.2f" % ((d.max(1) < 1).mean(), (d < 1).mean(), np.median(d)))
print("the same, mean distance of a group's corners under one level: %.3f" % (d.mean(1) < 1).mean())
h = g[8:][:, [0, 1, 2, 4, 5]]; mv = np.abs(h[:, :4] - h[:, :4].mean(1, keepdims=True)).sum((1, 2)) > 6; print("later groups that move by more than 6 levels in all: %d, %.3f of all" % (mv.sum(), mv.mean()))
R, S = 49032, 25727; A, B, W = [], [], []
for r in range(3):
    f = 42 + 6 * (R * r + S); u = np.median(P[f:f + 6 * 416 * 8].reshape(8, 416, 6, 3), 2); D = np.array([[np.median(np.linalg.norm(x - y, axis=1)) for y in u] for x in u])
    A += [D[1, 2], D[1, 4], D[2, 4]]; B += [D[3, 5], D[3, 6], D[5, 6]]; W += [D[i, j] for i in (1, 2, 4) for j in (3, 5, 6)]
f = lambda x: "%.2f to %.2f" % (min(x), max(x)); print("blocks of 416, typical distance of equal places, levels, three rounds: among 2, 3, 5:", f(A), "| among 4, 6, 7:", f(B), "| one of each:", f(W))
