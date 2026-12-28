"Do the panels run on into the strip? Rows just above the empty line (674-675) against rows just below it.   PY -B analysis/golden-strip/seam.py > analysis/golden-strip/seam.txt"
import sys; sys.path.insert(0, "analysis/golden-strip")
from lib import *
L = lit(golden())
def t(up, dn, x0, x1):
    a = dens(L[up][:, x0:x1], 0, 4).mean(0); b = dens(L[dn][:, x0:x1], 0, 4).mean(0); n = x1-x0
    r = {d: cor(a[max(0, -d):n-max(0, d)], b[max(0, d):n-max(0, -d)]) for d in range(-150, 151)}; return r[0], np.mean([r[0] > v for k, v in r.items() if abs(k) > 0]), max(r, key=r.get)
for side, x0, x1 in (("left half", 0, 384), ("right half", 386, 769)):
    for h in (6, 8, 10, 12):
        u = np.arange(674-h, 674); d = np.arange(676, 676+h); c = [t(np.arange(y-h, y), np.arange(y+2, y+2+h), x0, x1) for y in range(400, 662, 4)]
        print(f"{side}, {h} rows: " + " | ".join(f"{nm} {v[0]:.2f}, beats {v[1]:.3f}, best at {v[2]}" for nm, v in (("all rows", t(u, d, x0, x1)), ("even", t(u[u % 2 == 0], d[d % 2 == 0], x0, x1)), ("odd", t(u[u % 2 == 1], d[d % 2 == 1], x0, x1)))) + f" | control inside the panel: middle {np.median([q[0] for q in c]):.2f}, lowest tenth {np.quantile([q[0] for q in c], .1):.2f}, mark met in {np.mean([q[1] >= .99 for q in c]):.2f}")
