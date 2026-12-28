"""BREADTH: how the points lie by distance from the middle, and how long one ring is. Run like measure.py; output breadth_shells.txt"""
import numpy as np
P = np.concatenate([np.fromfile(f"viewer/composites/series/breadth-{i}.rgb", np.uint8).reshape(-1, 3) for i in (0, 1)]).astype(float); c = np.array([110, 107, 109]); r = np.linalg.norm(P - c, axis=1)
plane = np.min([abs((P[:, i] - c[i]) - (P[:, j] - c[j])) for i, j in ((0, 1), (1, 2), (0, 2))], 0) / 2 ** .5; off = plane > 4
print("points", len(P), "| within 30 levels of the middle %.3f, 40 to 60 %.4f, 60 to 78 %.4f, 78 to 95 %.4f, beyond 95 %.4f" % tuple(((r >= a) & (r < b)).mean() for a, b in ((0, 30), (40, 60), (60, 78), (78, 95), (95, 999))))
for a, b in ((30, 42), (42, 57), (57, 80), (80, 94), (94, 140)): w = (r >= a) & (r < b); print(f"  {a}-{b}: {w.sum()} points, off the three planes by over 4 levels {off[w].mean():.3f}; distance 5th, 50th, 95th of those {np.percentile(r[w & off], [5, 50, 95]).round(1).tolist() if (w & off).sum() > 20 else '-'}")
h = np.histogram(r[off], 70, (0, 140))[0] / (4 / 3 * np.pi * 8 * (np.arange(1, 71) ** 3 - np.arange(70) ** 3)); print("points per cubic level away from the planes, by 2 levels:", h.round(5).tolist())
x = P[len(P) // 4 // 90 * 90:][:60000] - c; T = np.arange(70, 100, .02); f = [abs(((x[:, 0] + 1j * x[:, 1]) * np.exp(-2j * np.pi * np.arange(60000) / t)).mean()) for t in T]; t = T[int(np.argmax(f))]; print("one ring lasts %.2f frames = %.2f entries of the list (85 entries were sent in 90 frames) = %.2f groups of five" % (t, t * 85 / 90, t * 85 / 450))
