"""Second check of FOND's settling lines, sharing only the reading of the colours. For each column the resting ratio is the median of rows 101-228; ratios of raw numbers, no angles. Prints the median of (distance below / distance above) for the first 20 rows, down and up, in each half of the columns, with the resting colour taken from another column as control. Run from the project folder."""
import sys, numpy as np; sys.path.insert(0, "analysis/mnat-repo/solids")
from fond_load import colours
P = colours().reshape(228, 200, 3); rng = np.random.default_rng(1)
for name, i, j, k in (("red/green", 0, 1, 2), ("green/blue", 1, 2, 0)):
    on = (P[..., i] >= 12) & (P[..., j] >= 12) & (P[..., k] < 8); L = np.where(on, np.log((P[..., j] + .5) / (P[..., i] + .5)), np.nan)
    rest = np.full(200, np.nan)
    for c in range(200):
        v = L[100:, c]; v = v[np.isfinite(v)]
        if len(v) >= 30 and np.std(v) < .15: rest[c] = np.median(v)
    ok = np.flatnonzero(np.isfinite(rest))
    def share(r, rows, lo, hi):
        d = L - r; a, b = d[rows][:-1, lo:hi], d[rows][1:, lo:hi]; q = np.isfinite(a) & np.isfinite(b) & (abs(a) > .08); return np.median(b[q] / a[q]) if q.sum() > 9 else np.nan, int(q.sum()), np.median(abs(b[q] - .75 * a[q])) if q.sum() > 9 else np.nan, np.median(abs(b[q] - a[q])) if q.sum() > 9 else np.nan
    for lo, hi in ((0, 100), (100, 200)):
        s = share(rest, slice(0, 21), lo, hi); r2 = rest.copy(); r2[ok] = rng.permutation(rest[ok]); c = share(r2, slice(0, 21), lo, hi)
        print(f"{name} columns {lo+1}-{hi}: share kept {s[0]:.2f} ({s[1]} pairs); error with 0.75 {s[2]:.3f}, unchanged {s[3]:.3f} | resting colour of another column: share {c[0]:.2f}")
