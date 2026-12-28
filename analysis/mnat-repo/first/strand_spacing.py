"""How far apart do the clips of STRAND 0 to 99 stand in their picture?  Each clip holds 1,500 pixels.  If they are cut from longer clips, the picture lines up best with that longer spacing.
For every spacing from 1,500 to 2,400: likeness of pixels 599 apart that belong to DIFFERENT clips (those inside one clip do not depend on the spacing).   python3 -I strand_spacing.py PROJECT"""
import sys, numpy as np
from PIL import Image
s = np.asarray(Image.open(sys.argv[1] + "/analysis/twitter-pages/strand-599-repeats-out.png").convert("RGB")).astype(float).reshape(-1, 3); c = s[:198 * 1500].reshape(198, 1500, 3)
def score(ids, step, w):                          # only pairs across clips
    a, b = [], []
    for k in ids:
        for m in range(1, 6):
            if k + m not in ids: continue
            lo = m * step - w                     # pixel j of clip k and pixel j + w - m*step ... of clip k+m
            j = np.arange(1500); q = j + w - m * step; ok = (q >= 0) & (q < 1500); a.append(c[k][j[ok]]); b.append(c[k + m][q[ok]])
    a, b = np.concatenate(a), np.concatenate(b)
    if len(a) < 2000: return np.nan
    a, b = a - a.mean(0), b - b.mean(0); return float((a * b).sum() / ((a * a).sum() * (b * b).sum()) ** .5)
for nm, ids in (("0 to 49", range(0, 50)), ("50 to 99", [k for k in range(50, 100) if k != 63])):
    for w in (599, 1198, 1797, 2396):
        r = {t: score(set(ids), t, w) for t in range(1500, 2400)}; r = {k: v for k, v in r.items() if v == v}
        if r: o = sorted(r, key=r.get)[::-1]; print(nm, f"rows {w // 599} apart: best spacing", [(k, round(r[k], 3)) for k in o[:4]], "; as posted, 1,500: %.3f" % r.get(1500, np.nan), "; middle %.3f" % np.median(list(r.values())))
