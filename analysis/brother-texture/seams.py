"""Which composites join with themselves well enough for this test? python -B -I seams.py pics.npz > seams.txt
For each side pair: likeness of the two edge lines at the best shift within 2, middle likeness of neighbouring lines inside, and the share of all shifts that do as well."""
import sys; import numpy as np
Z = np.load(sys.argv[1]); cc = lambda a, b: float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else 0.
print("name, size | top-bottom: join, inside, share of shifts as good | left-right: the same | both joins at least half of inside, and 2% of shifts or fewer as good")
for n in Z:
    if "/" in n: continue
    g = np.log1p(Z[n].astype(float).mean(2)); r = []
    for a in (g, g.T):
        s = [cc(a[-1], np.roll(a[0], k)) for k in range(a.shape[1])]; j = max(s[k] for k in (-2, -1, 0, 1, 2)); r.append((j, float(np.median([cc(a[i], a[i + 1]) for i in range(5, len(a) - 5, 3)])), float(np.mean(np.array(s) >= j))))
    ok = [x[0] >= x[1] / 2 and x[2] <= .02 for x in r]; print("%-18s %4d x %4d | %5.2f %5.2f %.3f | %5.2f %5.2f %.3f | %s" % (n, g.shape[1], g.shape[0], *r[0], *r[1], "BOTH" if all(ok) else "top-bottom" if ok[0] else "left-right" if ok[1] else "-"))
