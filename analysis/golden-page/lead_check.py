"""Second check of the rectangle in GOLDEN's top right, on the video's own colours: how much detail it has, and how the claimed place in DUAL compares with every place at least 8 pixels away, by likeness (mean taken off, so that a flat dim area cannot match) and by difference in levels.
   nice python3 -B analysis/golden-page/lead_check.py"""
import numpy as np
N = 769; V = np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8).reshape(N, N, 3).astype(float)
d = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)]); D = d[np.minimum(np.arange(N * N) * 2 + 1, len(d) - 1)].reshape(N, N, 3).astype(float)
A = V[0:104:2, 643:769:2]; h, w = A.shape[:2]; print("rectangle", h, "x", w, "| mean", A.mean((0, 1)).round(1), "spread", A.std((0, 1)).round(1), "lowest", A.min((0, 1)), "highest", A.max((0, 1)))
a = A - A.mean((0, 1)); R = []
for name, S in (("DUAL", D), ("DUAL flipped", D[:, ::-1])):
    for r in range(N - 2 * h + 1):
        for c in range(N - 2 * w + 1):
            B = S[r:r + 2 * h:2, c:c + 2 * w:2]; b = B - B.mean((0, 1)); R.append(((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-9), np.abs(A - B).mean(), name, r, c))
R.sort(reverse=True); t = R[0]; print(len(R), "places | best: likeness %.4f, difference %.2f levels, %s row %d column %d" % t)
o = [q for q in R if q[2] != t[2] or max(abs(q[3] - t[3]), abs(q[4] - t[4])) >= 8]; print("best at least 8 pixels away: likeness %.4f, difference %.2f levels, %s row %d column %d" % o[0]); m = min(o, key=lambda q: q[1]); print("smallest difference at least 8 pixels away: %.2f levels (likeness %.4f)" % (m[1], m[0]))
for y, x in ((1, 0), (0, 0), (1, 1)): B = V[y:104 + y:2, 643 + x:769:2]; k = min(w, B.shape[1]); b = B[:, :k]; q = D[t[3] + y:t[3] + y + 2 * h:2, t[4] + x:t[4] + x + 2 * k:2][:len(b), :k]; b = b[:len(q)]; print("the other pixels of the same area, row +%d column +%d: difference %.1f levels" % (y, x, np.abs(b - q).mean()))
