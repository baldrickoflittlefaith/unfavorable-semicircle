"""Can the dropped pixels be named from public material alone?  (a) BRILL 49999 against the BRILL videos.  (b) LOCK against itself, all 15 offsets."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[2])
import numpy as np
R = PROJECT + "/"
rd = lambda p: np.fromfile(R + "viewer/composites/" + p, np.uint8).reshape(-1, 3).astype(float)
from PIL import Image
q = np.asarray(Image.open(R + "sources/community-wiki/docs/BRILL_composite.full.png")); b = np.full((50000, 3), np.nan)
b[:30000] = np.where(q[..., 3:] > 0, q[..., :3], np.nan).reshape(-1, 3); print("BRILL videos with a colour in the public composite (saved 2018 at the latest)", int((~np.isnan(b[:, 0])).sum()))
v = rd("one-offs/brill-49999-long.rgb"); t = np.arange(len(v)); ok_ = ~np.isnan(b[:, 0])
print("\n(a) BRILL 49999 frames", len(v)); out = []
for start in (-1, 0, 1):
    for k in range(15):
        i = np.floor((t * 19 + k) / 15).astype(int) + start; m = (i >= 0) & (i < 50000); m[m] &= ok_[i[m]]
        out.append((abs(v[m] - b[i[m]]).mean(), start, k, int(m.sum())))
for o in sorted(out)[:5]: print("  mean difference %.3f  start %+d  offset %d/15  frames %d" % o)
print("\n(b) LOCK on itself: likeness of each shown pixel to shown pixels one row up and down, 250 wide"); L = rd("one-offs/lock.rgb").mean(1); t = np.arange(len(L)); out = []
for k in range(15):
    A = np.full(62520, np.nan); A[np.floor((t * 19 + k) / 15).astype(int)] = L; A = A[:62500].reshape(250, 250)
    s = []
    for dx in (-1, 0, 1):
        a, c = A[:-1, 1:-1], A[1:, 1 + dx:249 + dx]; m = ~np.isnan(a) & ~np.isnan(c); s.append(np.corrcoef(a[m], c[m])[0, 1])
    out.append((round(float(np.mean(s)), 5), round(float(s[1]), 5), k))
for o in sorted(out, reverse=True): print("  mean likeness %.5f  straight down %.5f  offset %d/15" % o)
print("true offset for LOCK (from the posted picture): 5/15")
