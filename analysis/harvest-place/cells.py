"""Draws the cells. python cells.py > cells.tsv"""
import numpy as np
from lib import *
water(*merc(54, -90), 1000, 500, "s"); f = WORK + "/coarse.bin"      # the first call makes the joined file
subprocess.run(["gdal_translate", "-q", "-of", "ENVI", "-r", "nearest", "-tr", "0.002", "0.002", WORK + "/water.vrt", f], check=True)
Z = np.fromfile(f, np.uint8).reshape(5000, -1); Z = (Z >= 50) & (Z <= 100)
def share(a, b):
    h, v = 50 / 111.2 / np.cos(np.radians(a)), 50 / 111.2; p = Z[int((60 - a - v) / .002):int((60 - a + v) / .002), int((120 + b - h) / .002):int((120 + b + h) / .002)]; return p.mean()
print("tag\tkind\tlat\tlon\twater"); out = []
cl = [("claim1", 53.9, -73.3), ("claim2", 53.9, -71.8)]; ws = [share(a, b) for t, a, b in cl]
for (t, a, b), w in zip(cl, ws): out.append((t, "claim", a, b, w))
for i, a in enumerate((53.0, 53.9, 54.8)):
    for j, b in enumerate(np.arange(-77.8 + .75, -66, 1.5)):
        if any(abs(a - x) < .5 and abs(b - y) < 1.4 for _, x, y in cl): continue
        out.append(("wide%d%02d" % (i, j), "wider", a, round(b, 2), share(a, b)))
g = np.random.default_rng(1); lo, hi = min(ws) / 2, max(ws) * 2; got = []; n = 0
while len(got) < 110 and n < 200000:
    n += 1; a, b = g.uniform(50.8, 59.2), g.uniform(-119, -58)
    if 51.6 < a < 56.4 and -79.5 < b < -64.5: continue
    if any(abs(a - x) < .92 and abs(b - y) * np.cos(np.radians(a)) < .92 for _, _, x, y, _ in got): continue
    w = share(a, b)
    if lo <= w <= hi: got.append(("c%03d" % len(got), "control", round(a, 4), round(b, 4), w))
for r in out + got: print("%s\t%s\t%.4f\t%.4f\t%.4f" % r)
