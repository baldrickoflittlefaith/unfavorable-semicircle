"""Q2 of CHECKS.txt. From the project folder: PYTHON -B analysis/harvest-bands/rows.py"""
import numpy as np
from scipy.ndimage import uniform_filter1d as U
raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); p = raw[:, [c for c in range(750) if c % 15 != 8]].astype(float); b = p[629:699]; rng = np.random.default_rng(1)
O, SIDE = np.array([-10.5, -11.]), 138.
# a lines
def spec(x): y = x - U(x, 15, axis=1); y *= np.hanning(700)[None, :, None]; f = np.abs(np.fft.rfft(y, axis=1)) ** 2; f /= f[:, 30:].mean(1, keepdims=True); m = f.mean((0, 2)); return m / np.array([np.median(m[max(5, i - 20):i + 21]) for i in range(len(m))])
def lines(m): return [(i, m[i]) for i in np.argsort(-m) if i > 20 and abs(i / 50 - round(i / 50)) * 50 > 1.5][:4]
def show(L): return ", ".join("%.4f (%.2f)" % (i / 700, v) for i, v in L)
print("a, real: strongest frequencies in cycles a pixel, times their surroundings:", show(lines(spec(b[..., :2]))), "| at 1/3: %.2f, 1/4: %.2f, 1/6: %.2f" % tuple(spec(b[..., :2])[[233, 175, 117]]))
C = np.array([(1, 0), (1, 1), (0, 0)]) - np.array([2 / 3, 1 / 3])
for h in (.27, .54, 1.08):
    x = np.round(b[..., :2] + rng.uniform(-.5, .5, (70, 700, 2)) + h * np.stack([C[(np.arange(700) + rng.integers(3)) % 3] for _ in range(70)])); print("   with corners of a square of %.2f levels added: at 1/3 %.2f" % (h, spec(x)[232:235].max()))
# b area
M = b[..., :2].reshape(70, 50, 14, 2).mean(2); foot = lambda X: np.sqrt(np.linalg.det(np.array([np.cov(x.T) for x in X]))); F = foot(M); med = np.median(F)
se = np.std([np.median(rng.choice(F, 70)) for _ in range(2000)]); print("b, footprint of a row: middle %.2f +- %.2f" % (med, se))
d = np.diff(M, axis=1); noise = 0.
LV = 9; g = np.arange(2 ** LV); T = np.array([sum(((k >> i) & 1) << (2 * i) for i in range(LV)) for k in g]); r, q = np.meshgrid(g, g, indexing="ij"); k = np.argsort((2 * T[r] + T[q]).ravel()); P = np.stack([r.ravel()[k], q.ravel()[k]], 1) * SIDE / 2 ** LV + O
P = P[((P > 3) & (P < 118)).all(1)]                                    # the sheet, in list order, as far as the bands reach
def rows(K, starts=None, n=45):
    step = len(P) / n; s = np.arange(n) * step + rng.uniform(0, step * (1 - 1 / K) + 1) if starts is None else starts; i = (s[:, None] + np.arange(700)[None] / 700 * step / K).astype(int).clip(0, len(P) - 1); return P[i]
nz = 1.0 ; ok = []
for K in np.arange(1, 12.5, .5):
    v = []
    for _ in range(40): x = np.round(rows(K) + rng.normal(0, nz, (45, 50)).repeat(14, 1)[..., None] * .3 + rng.normal(0, .8, (45, 700, 2))).reshape(45, 50, 14, 2).mean(2); v.append(np.median(foot(x)))
    v = np.mean(v); hit = abs(v - med) < 2 * se; ok += [K] * int(hit); print("   K %.1f: footprint %.2f%s" % (K, v, "  fits" if hit else ""))
print("   K from %s to %s" % (min(ok, default="-"), max(ok, default="-")))
# c constant steps
T6 = np.array([sum(((k >> i) & 1) << (2 * i) for i in range(6)) for k in range(64)])
def starts(X):
    a = X[:, :2].mean(1) if X.shape[1] == 50 else X[:, :28].mean(1); v = np.clip(((a - O) / SIDE * 64).astype(int), 0, 63); return 2 * T6[v[:, 0]] + T6[v[:, 1]]
full = np.clip(((P - O) / SIDE * 64).astype(int), 0, 63); full = 2 * T6[full[:, 0]] + T6[full[:, 1]]; place = lambda k: np.searchsorted(full, k) / len(P) * 45     # place in the list, in kept rows
def spread(X): s = np.diff(place(starts(X))); return s.std(), np.median(np.abs(s - 1)), np.abs(np.arange(45) + .5 - place(starts(X)) - np.median(np.arange(45) + .5 - place(starts(X)))).max()
real = spread(b[:45, :, :2]); K = np.median(ok) if ok else 5
con = np.array([spread(rows(K) + rng.normal(0, .5, (45, 1, 2))) for _ in range(100)]); ran = np.array([spread(rows(K, np.sort(rng.uniform(0, len(P) * (1 - 1 / K / 45), 45))) + rng.normal(0, .5, (45, 1, 2))) for _ in range(100)])
for i, n in enumerate(("spread of the steps", "middle distance of a step from 1", "largest distance from an even row of starts")): print("c, %s, rows 630-674: %.2f | constant steps %.2f to %.2f | random starts %.2f to %.2f, share under the real one %.2f" % (n, real[i], con[:, i].min(), con[:, i].max(), ran[:, i].min(), ran[:, i].max(), (ran[:, i] < real[i]).mean()))
print("   place of the starts in the list, in kept rows:", place(starts(b[:45, :, :2])).round(1))
