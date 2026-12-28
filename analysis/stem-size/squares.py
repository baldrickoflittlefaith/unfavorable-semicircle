"""STEM's first colours: is each group of five a square, drawn corner by corner and closed?
A square needs: the fifth point back on the first, opposite corners the same distance from the middle, sides equal, diagonals at 90 degrees, all in one plane.
nice python3 -B analysis/stem-size/squares.py > analysis/stem-size/squares.txt"""
import numpy as np
P = np.fromfile("viewer/composites/one-offs/stem.rgb", np.uint8).reshape(-1, 3).astype(float); n = len(P) // 6; g = P[:n * 6].reshape(n, 6, 3)[:, [0, 1, 2, 4, 5]]   # places 2 and 3 are the repeat
print("group: middle | size (middle to corner) | 5th back on 1st, miss | middles of the two diagonals, distance apart | the diagonals' lengths | angle between them | facing (unit vector)")
for i in range(9):
    a, b, c, d, e = g[i]; m = (a + b + c + d) / 4; u, v = c - a, d - b; k = np.cross(u, v); s = np.linalg.norm
    print(i + 1, "|", m.round(0).tolist(), "| %.0f | %.1f | %.1f | %.0f and %.0f | %.0f |" % (np.mean([s(x - m) for x in (a, b, c, d)]), s(e - a), s((a + c) / 2 - (b + d) / 2), s(u), s(v), np.degrees(np.arccos(u @ v / s(u) / s(v))) if s(u) * s(v) else 0), (k / max(s(k), 1e-9)).round(2).tolist())
# the rest of the video: is the 5th place still closer to the 1st than the 3rd is? Only groups with any movement inside them
h = g[8:]; f = lambda i, j: np.abs(h[:, i] - h[:, j]).sum(1); mv = np.abs(h[:, :4] - h[:, :4].mean(1, keepdims=True)).sum((1, 2)); print("later groups, movement inside a group in levels: middle %.2f, 99th in 100 %.2f, most %.1f" % tuple(np.percentile(mv, [50, 99, 100])))
for t in (3, 6, 12, 24): k = mv > t; print("over %d levels: %d groups, average difference 1st-5th %.2f, 1st-3rd %.2f, 2nd-4th %.2f, 1st-2nd %.2f, 4th-5th %.2f" % ((t, k.sum()) + tuple(f(i, j)[k].mean() if k.any() else 0 for i, j in ((0, 4), (0, 2), (1, 3), (0, 1), (3, 4)))))
