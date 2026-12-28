#!/usr/bin/env python3
"""Do HARVEST's 13 spoken Cs keep to the plays of its three recordings? From the project folder: python3 -B analysis/reconcile/harvest_cs.py > analysis/reconcile/harvest_cs.txt   Marks in CHECKS.txt."""
import re, numpy as np
T = np.array([416.89,738.27,1024.67,2108.17,4128.66,12075.56,15605.84,17072.6,22414.37,22832.21,23137.91,23584.70,23932.0])  # from analysis/signals/harvest_c.py
import os
END = os.path.getsize("viewer/composites/one-offs/harvest.rgb") / 3 / 15
P, name = [], ""
for l in open("analysis/harvest-map/table.txt"):
    if m := re.match(r"(\w+): \d+ plays", l): name = m[1]
    if m := re.match(r"\s+(\d+):(\d+):(\d+) to\s+(\d+):(\d+):(\d+)", l):
        a = list(map(int, m.groups())); P.append((name, a[0]*3600+a[1]*60+a[2], a[3]*3600+a[4]*60+a[5]))
s, e = np.array([p[1] for p in P]), np.array([p[2] for p in P]); edge = np.concatenate([s, e])
inside = lambda t: ((t[..., None] >= s) & (t[..., None] <= e)).any(-1).sum(-1)
near = lambda t: np.median(np.abs(t[..., None] - edge).min(-1), -1)
sh = (T + np.random.default_rng(0).random((20000, 1)) * END) % END
print(f"HARVEST {END:.0f} s, {len(P)} plays of {len(set(p[0] for p in P))} recordings")
for nm, f in (("inside a play", inside), ("median distance to a start or end, s", near)):
    a, q = f(T), f(sh); print(f"{nm}: {a:.1f}; moved round: middle {np.median(q):.1f}, 5% to 95% {np.percentile(q,5):.1f} to {np.percentile(q,95):.1f}; two-sided luck {min(1, 2*min((q>=a).mean(), (q<=a).mean())):.3f}")
for t in T:
    h = [f"{n} at {t-a:.0f} s of {b-a}" for n, a, b in P if a <= t <= b]; print(f"  {t:9.2f}  {', '.join(h) or '-'}")
