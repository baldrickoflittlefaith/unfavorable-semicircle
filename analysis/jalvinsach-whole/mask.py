"1a: the shifts of the mask, their rule, the lower rows.   PY -B analysis/jalvinsach-whole/mask.py > analysis/jalvinsach-whole/mask.txt"
import sys; sys.path.insert(0, "analysis/jalvinsach-whole")
from common import *
g = np.random.default_rng(1); sk = np.flatnonzero(GRID).tolist() + LINES
s, z = shifts(skip=sk); r = np.arange(2, 251); N = 43; q = s[:N]
print("shifts of rows 2 to 44:", q.tolist()); print("their scores in standard units:", np.round(z.min(1)[:N], 1).tolist())
T = lambda k: np.roll(np.tile(H, 4), k)[700:1700]
on = [round(float(lit[i + 1][T(s[i]) == 1].sum() / max(1, lit[i + 1].sum())), 3) for i in range(60)]; print("share of dots on white marks, rows 2 to 61:", on)
def stat(q):
    a = q - q.mean(); v = (a * a).sum(); c = [abs((a[k:] * a[:-k]).sum() / v) for k in range(1, 11)]; f = np.abs(np.fft.rfft(a, 430))[10:]; d = np.sign(np.diff(q)); return c + [f.max() / np.sqrt(v), abs((d[1:] * d[:-1] < 0).sum() - 27.3)]
nm = [f"likeness to the row {k} before" for k in range(1, 11)] + ["strongest wave", "ups and downs, distance from 27.3"]
t = np.array(stat(q)); C = np.array([stat(g.permutation(q)) for _ in range(10000)]); p = ((C >= t - 1e-12).sum(0) + 1) / 10001
for n, a, b in zip(nm, t, p): print(f"   {n}: {a:.3f}   p {b:.3f}")
print("lowest p, corrected for 12:", round(min(1, p.min() * 12), 3)); print("middle step between neighbours %.1f, between rows two apart %.1f" % (np.median(abs(np.diff(q))), np.median(abs(q[2:] - q[:-2]))))
x = np.sort(q); lo, hi = q.min(), q.max(); from scipy import stats
print("lowest, highest, mean, spread:", lo, hi, round(q.mean(), 2), round(q.std(), 2), "; an even spread over -25..25 has 14.7"); print("Kolmogorov against even over -25..25: %.3f p %.3f; against a bell: %.3f p %.3f" % (*stats.kstest(q + g.uniform(-.5, .5, N), stats.uniform(-25.5, 51).cdf), *stats.kstest((q - q.mean()) / q.std(), "norm")))
for c, n in enumerate(("red", "green", "blue")): sc, _ = shifts(LIT[..., c], skip=sk); print(n, "alone: same shift in", int((sc[:27] == s[:27]).sum()), "of rows 2 to 28 (27)")
print("\nLOWER ROWS: rank of H's best score within +-25 among 200 marks with shuffled runs (0 = best)")
z1 = shifts(lo=-25, hi=25, skip=sk)[1].min(1); R = np.array([shifts(h=runs_shuffled(H, g), lo=-25, hi=25, skip=sk)[1].min(1) for _ in range(200)]); rank = (R <= z1).mean(0)
for a in range(0, 249, 20): k = rank[a:a + 20]; m = np.median(k); print(f"   rows {a+2} to {min(250,a+21)}: middle rank {m:.3f}, p {(np.median(g.random((20000, len(k))), 1) <= m).mean():.4f}")
