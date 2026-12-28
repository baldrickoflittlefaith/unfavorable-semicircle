"""Q1 of CHECKS.txt: the order inside the rows. From the project folder: PYTHON -B analysis/harvest-bands/inner.py"""
import numpy as np
raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); p = raw[:, [c for c in range(750) if c % 15 != 8]].astype(float)
M = p[629:699].reshape(70, 50, 14, 3).mean(2)[..., :2]; I, J = np.triu_indices(50, 1); LV = 6
T = np.array([sum(((k >> b) & 1) << (2 * b) for b in range(LV)) for k in range(2 ** LV)])
def agree(order, ox, oy, s, rows):
    greenfirst, fr, fg = order; r = np.clip(((M[rows, :, 0] - ox) / s * 64).astype(int), 0, 63); g = np.clip(((M[rows, :, 1] - oy) / s * 64).astype(int), 0, 63)
    r = 63 - r if fr else r; g = 63 - g if fg else g; k = T[r] + 2 * T[g] if greenfirst else 2 * T[r] + T[g]
    d = k[:, J] - k[:, I]; n = (d != 0).sum(1); return ((d > 0).sum(1)[n > 0] / n[n > 0]).mean()
odd, even = np.arange(0, 70, 2), np.arange(1, 70, 2)
G = [(ox, oy, s) for s in np.arange(126, 145, 1.) for ox in np.arange(-15, -2.9, .5) for oy in np.arange(-13, -.9, .5)]
for order in [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]:
    A = np.array([[agree(order, *g, rows) for rows in (odd, even)] for g in G]); i, j = A[:, 0].argmax(), A[:, 1].argmax()
    print("%s first, red %s, green %s: AGREE %.3f (fitted on odd rows %.3f at origin %.1f, %.1f side %.0f, read on even %.3f; fitted on even %.3f at %.1f, %.1f side %.0f, read on odd %.3f)" % ("green" if order[0] else "red", *("falling" if x else "rising" for x in order[1:]), (A[i, 1] + A[j, 0]) / 2, A[i, 0], *G[i], A[i, 1], A[j, 1], *G[j], A[j, 0]), flush=True)
    if order == (0, 0, 0): best = G[int(A.sum(1).argmax())]; print("   best square on all rows", best, "AGREE %.3f" % A.mean(1).max())
rng = np.random.default_rng(1); w = []
for _ in range(500):
    d, a = rng.uniform(3, 60), rng.uniform(0, 2 * np.pi); s = rng.uniform(126, 144); w.append(agree((0, 0, 0), best[0] + d * np.cos(a), best[1] + d * np.sin(a), s, np.arange(70)))
print("500 wrong squares: mean %.3f, highest %.3f" % (np.mean(w), max(w)))
