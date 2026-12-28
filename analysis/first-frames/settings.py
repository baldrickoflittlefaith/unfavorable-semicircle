"""M of CHECKS.txt.   nice PYTHON -B analysis/first-frames/settings.py WORK > analysis/first-frames/settings.txt   (project folder; uses made.py)"""
import sys, io, contextlib, numpy as np
from PIL import Image
m = open("analysis/first-frames/made.py").read(); exec("import subprocess, os\nW = sys.argv[1]\n" + m[m.index("def film"):m.index("T = 1024")])
Q = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).reshape(-1, 3).astype(float); rd = lambda p: np.fromfile(f"viewer/composites/{p}.rgb", np.uint8).reshape(-1, 3).astype(float)
X = [rd(f"brine/{k}") for k in range(16)]; BR = [np.abs(np.diff(rd(f"series/breadth-{k}")[:200002], axis=0)).max(1) <= 1 for k in (0, 1)]; BO = np.minimum(np.array([np.abs(np.diff(rd(f"series/brother-{k}")[:10690], axis=0)).max(1) for k in range(16)]), 20).mean(0)
LG = np.stack([np.mean([np.log(3 + np.linalg.norm(X[k] - Q[np.clip(10000 * k + np.clip(np.round(np.arange(5407) * 1.85).astype(int) + d, 0, 10005), 0, len(Q) - 1)], axis=1)) for k in range(16)], 0) for d in range(-9, 6)])
def brine(p, n=5407): p = p[:n]; f = np.arange(len(p)); d = p - np.round(f * 1.85).astype(int) + 9; ok = (d >= 0) & (d < 15); return float(np.where(ok, LG[np.clip(d, 0, 14), f], 4).mean())
def breadth(p, n): p = p[:n + 1]; q = (p[:-1] % 6 == 2) & (p[1:] == p[:-1] + 1); e = [b[:len(q)] for b in BR]; return float(np.mean([x[q].mean() - x[~q].mean() for x in e]))
def brother(p, n): p = p[:n + 1]; r = np.diff(p) == 0; return float(BO[:len(r)][r].mean() - BO[:len(r)][~r].mean())
print("way, lateness in frames of 1/30 s | BRINE all frames, first 13, count of 5407 | BREADTH first 200, 200,000, count of 788571 | BROTHER first 200, all, count of 10690 | FOND changes, count of 42751 | CLEAN count of 31713 | BRILL 49999 count of 39474")
for how in ("cfr", "near", "down"):
    for l in np.arange(0, 1.55, .1):
        t = l / 30 + 1e-7 * (l > 0); a = save(10000, "111/2", how, t); b = save(893712, "34", how, t); c = save(8196, "23", how, t); d = save(5700, "4", how, t); e = save(32768, "31", how, t); g = save(50000, "38", how, t)
        print(f"{how} {l:.1f} | {brine(a):.3f} {brine(a, 13):.3f} {len(a)} | {breadth(b, 199):.2f} {breadth(b, 200000):.2f} {len(b)} | {brother(c, 200):.1f} {brother(c, 10689):.1f} {len(c)} | {(np.flatnonzero(np.diff(d[:60])) + 1)[:4].tolist()} {len(d)} | {len(e)} | {len(g)}", flush=True)
