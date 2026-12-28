"""What the hidden picture of BREADTH was laid on, and which of its properties makes the discs. Marks: CHECKS.txt.
From the project folder: nice PYTHON -B analysis/breadth-page/v3/texture.py WORK > analysis/breadth-page/v3/texture.txt    WORK holds align.npz and rule.npz (align.py and rule.py of analysis/breadth-mixed). Draws discs.png"""
import sys; sys.path[:0] = ["analysis/shorter-pages", "analysis/breadth-mixed"]
W = sys.argv[1]
from holds import *; from list import entry
import kit; from kit import *; kit.O = "analysis/breadth-page/v3/"
F6 = np.array([[1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 1, 1], [0, 0, 1], [1, 0, 1.]]); rng = np.random.default_rng(0)
fr, O, Q, *_ = table(W); z = np.load(W + "/rule.npz"); H, h = z["H"], z["h"]
# M1: H is the hue read (0 to 5, 6 unchanged, -1 not read); G has it at its place in the list
en = entry(414, fr); G = np.full(en[-1] + 1, -1); G[en] = H
def eq(d): a, b = G[:-d], G[d:]; ok = (a >= 0) & (b >= 0) & (a < 6) & (b < 6); return (a[ok] == b[ok]).mean()
S = {d: eq(d) for d in range(60, 1500)}
gain = lambda d: S[d] - np.mean([S[d + s * k] for s in (-1, 1) for k in range(8, 21)])
print("M1 lag 1376: equal %.3f, gain %+.3f" % (S[1376], gain(1376)))
rings = {d: gain(d) for d in range(96, 1345, 96)}; print("   whole rings, gain:", ", ".join("%d: %+.3f" % (d, v) for d, v in rings.items())); print("   largest %+.3f" % max(rings.values()))
print("   for comparison, spread of the gain over all lags 100 to 1,340: %.3f; highest %+.3f" % (np.std([gain(d) for d in range(100, 1341)]), max(gain(d) for d in range(100, 1341))))
# M2: frames beyond 95 levels
raw = [np.fromfile(f"viewer/composites/series/breadth-{v}.rgb", np.uint8).reshape(-1, 3).astype(float) for v in (0, 1)]
far = lambda X: np.linalg.norm(X - CEN, axis=1) > 95
a, b = raw[0][:258609], np.concatenate([raw[0][258609:], raw[1]]); print("M2 frames beyond 95 levels: up to frame 258,608 %d of %d = %.4f; after it %d of %d = %.6f" % (far(a).sum(), len(a), far(a).mean(), far(b).sum(), len(b), far(b).mean()))
# M3: hues laid on the calculated corners
def lay(Q, t):   # t: weights of the three colours, 0 for the smallest number, 1 for the largest
    lo, hi = Q.min(1)[:, None], Q.max(1)[:, None]; return lo + (hi - lo) * t
def known(Q, k): X = lay(Q, F6[np.minimum(k, 5)]); return np.where((k == 6)[:, None], Q, X)
def circle(n): u = rng.random(n) * 6; return np.clip(np.abs((u[:, None] - np.array([0, 2, 4]) + 3) % 6 - 3) * -1 + 2, 0, 1)
ok = H >= 0; Qk, k = Q[ok], H[ok]; plane = lambda X: np.sort(np.abs(X - X[:, [1, 2, 0]]), 1)[:, 0] < 4
sets = [("Calculated model", Qk), ("Hues of BREADTH", known(Qk, k)), ("Same hues, shuffled", known(Qk, rng.permutation(k))), ("Hues of all kinds", lay(Qk, circle(len(Qk))))]
print("M3 frames whose hue is read:", len(Qk))
for n, X in [("as sent", O[ok])] + sets: f = far(X); print("   %-22s beyond 95 levels %.4f; of these on a plane %s; farthest %.1f" % (n, f.mean(), "%.3f" % plane(X[f]).mean() if f.any() else "-", np.linalg.norm(X - CEN, axis=1).max()))
A = np.array([[2, -1, -1], [0, 3 ** .5, -3 ** .5]]) / 6 ** .5; im, d = sheet(940)
for i, (n, X) in enumerate(sets):
    x0, y0 = 250 + 500 * (i % 2), 265 + 470 * (i // 2); d.text((x0, y0 - 228), n, font=font(40), fill=INK, anchor="mm"); q = (X[::3] - CEN) @ A.T * 1.95; c = np.clip(X[::3] * 1.25, 0, 255).astype(int)
    px = im.load()
    for (u, v), t in zip(q, c):
        u, v = int(x0 + u), int(y0 + 15 - v)
        if 0 <= u < 999 and 0 <= v < im.height - 1:
            for e in ((0, 0), (1, 0), (0, 1), (1, 1)): px[u + e[0], v + e[1]] = tuple(t)
save(im, "discs.png")
