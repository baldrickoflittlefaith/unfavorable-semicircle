#!/usr/bin/env python3
"""On which frames do the colours of the 3D shapes change? From the project folder: python3 -B analysis/reconcile/hold.py > analysis/reconcile/hold.txt   See CHECKS.txt."""
import glob, re, numpy as np
C = "viewer/composites/"
for n in "dual fend locus breadth slim".split() + ["stem", "cullet", "diagonal", "hull", "jalvinsach", "root"]:
    fs = sorted(glob.glob(C + f"series/{n}-[0-9]*.rgb"), key=lambda f: int(re.findall(r"-(\d+)\.", f)[0])) or [C + f"one-offs/{n}.rgb"]
    for f in fs[:3] + fs[-1:] if len(fs) > 3 else fs:
        a = np.fromfile(f, np.uint8).reshape(-1, 3).astype(np.float32); d = (np.diff(a, axis=0) ** 2).sum(1); d = np.minimum(d, np.percentile(d, 99.5) + 1e-9)
        s = {p: (np.array([d[(k - 1) % p::p].mean() for k in range(p)])) for p in range(2, 13)}
        r = {p: v.max() / v.sum() * p for p, v in s.items()}; share = {p: v.max() / v.sum() for p, v in s.items()}
        print(f"{f.split('/')[-1]:16s} frames {len(a):7d}  unchanged {100 * (d == 0).mean():3.0f}%  " + "  ".join(f"{p}:{share[p]:.2f}" for p in (2, 3, 4, 5, 6, 10, 12)) + f"  six places: {np.round(s[6] / s[6].sum(), 2).tolist()}")
