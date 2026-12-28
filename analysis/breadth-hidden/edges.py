"""The edges of the source picture (a look, no mark).   nice PYTHON -B analysis/breadth-hidden/edges.py WORK > analysis/breadth-hidden/edges.txt   (after hues.py)"""
import sys, numpy as np
z = np.load(sys.argv[1] + "/hues.npz"); en = z["en"]; ok = (en >= 0) & (en < 1376 * 217); e = en[ok]; x, y = e % 1376, e // 1376; O, Q, h, p, w = (z[k][ok] for k in ("O", "Q", "h", "p", "wide")); lo, hi = Q.min(1), Q.max(1); s = hi - lo
print("place of each colour between the corner's smallest (0) and largest (1) number, weighted by the range; hue in degrees; share of strong corners off all seven forms")
for c in (0, 1, 2, 3, 1372, 1373, 1374, 1375):
    m = (x == c) & (y < 213); t = [((O[m, i] - lo[m]) * s[m]).sum() / (s[m] ** 2).sum() for i in range(3)]; b = m & w; print(f"  column {c}: {m.sum()} frames, red {t[0]:.3f} green {t[1]:.3f} blue {t[2]:.3f}; off the seven forms {z['oth'][ok][b].sum()} of {b.sum()}")
    if c in (0, 1375): print("     green, by 30 rows:", [round(float((((O[:, 1] - lo) * s)[m & (y // 30 == r)]).sum() / (s[m & (y // 30 == r)] ** 2).sum()), 2) for r in range(7)], f"; hue {240 - 60 * t[1] / t[2]:.0f} degrees")
print("clear forms by list row: red yellow green cyan blue magenta unchanged")
for r in (0, 1, 2, 207, 208, 209, 210, 211, 212, 213, 214, 215): print("  row", r, np.bincount(h[(y == r) & (p > .95)], minlength=7).tolist())
