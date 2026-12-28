"""FORM at the right columns, and HARVEST without the bands and the rectangle. Marks in CHECKS.txt, 2b and 4."""
import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): from follow import show, f, h
from scan import signals, spectrum, windows
show("FORM, down columns 1632-1663, rows 86-205", f[86:206, 1632:].transpose(1, 0, 2), 6)
for m in (4, 6): show(f"FORM, the same, every second row, period {m}", f[86:206:2, 1632:].transpose(1, 0, 2), m)
show("FORM, rows 86-205, along the rows of columns 1628-1663", f[86:206, 1628:], 4)
print("\nmean brightness, every row from 86 of FORM, columns 1632-1663:", f[86:206, 1632:].mean((1, 2)).round(0).tolist())
print("mean brightness of the columns 1624-1663, all rows:", f[:, 1624:].mean((0, 2)).round(0).tolist())
print("\nHARVEST without rows 1-150 and 630-699: score, window, highest control")
q = np.concatenate([h[150:629]]); L = 120; grid = np.arange(1, 60) / 120; far = np.array([min(abs(x - k) for k in (1/6, 1/4, 1/3)) * L > 2.4 and x > .05 and x < .475 for x in grid])
for nm, p in (("rows", q), ("columns", q.transpose(1, 0, 2))):
    H, W = p.shape[:2]; c = np.unique(np.r_[np.arange(0, W - L + 1, L), W - L]); S = (c[:, None] + np.arange(H) * W).ravel()
    for s, v in signals(p.reshape(-1, 3)).items():
        F = np.r_[1/6, 1/4, 1/3, grid]; P, good = spectrum(v, L, S, F); R = np.empty_like(P)
        for j, x in enumerate(F):
            d = np.abs(grid - x) * L; m = P[:, 3:][:, (d > 2.4) & (d < 9.6)].mean(1); R[:, j] = np.where(m > 0, P[:, j] / np.maximum(m, 1e-12), 1)
        best = np.full(len(F), -9.); at = [None] * len(F)
        for k in range(len(c)):
            b, a = windows(R[k * H:(k + 1) * H], good[k * H:(k + 1) * H])
            for j in np.flatnonzero(b > best): best[j] = b[j]; at[j] = (*a[j], k)
        print(nm, s, [(m, round(float(best[j]), 1), at[j]) for j, m in enumerate((6, 4, 3))], "control", round(float(best[3:][far].max()), 1))
