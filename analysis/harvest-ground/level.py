"""Second question of CHECKS.txt: does the edge of the black areas show at which level the water stood?"""
import os, sys, numpy as np; OCC = sys.argv[1]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../harvest-place"))
import refine as r
from lib import *
from scipy import ndimage as N
p = np.loadtxt(r.s.HERE + "/best.txt") if hasattr(r.s, "HERE") else np.loadtxt(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../harvest-place/best.txt"))
H, W, q = 296, 631, 2801; yy, xx = [v.ravel().astype(float) for v in np.mgrid[:H, :W]]; e, n = r.ground(p, xx, yy)
o = np.fromfile(OCC, np.uint8).reshape(q, q); far = N.distance_transform_edt(~((o >= 1) & (o <= 100))) * 10.
i = np.rint((q - 1) / 2 + (n - p[5]) / 10).astype(int), np.rint((q - 1) / 2 + (e - p[4]) / 10).astype(int); occ, far = o[i].reshape(H, W), far[i].reshape(H, W)
a = panel(); black = a["black"] > .5; keep = N.uniform_filter((a["white"] > .5).astype(float), 11) < .3
G = [("dry, over 91 m", (occ == 0) & (far > 91)), ("dry, nearer", (occ == 0) & (far <= 91))] + [(f"{u}-{v}", (occ >= u) & (occ <= v)) for u, v in ((1, 10), (11, 30), (31, 50), (51, 70), (71, 90), (91, 99), (100, 100))]
b = (np.mgrid[:H, :W] // 32); b = b[0] * 100 + b[1]; ids = np.unique(b); rng = np.random.default_rng(3)
draw = [rng.choice(len(ids), len(ids)) for _ in range(1000)]
print("occurrence values outside 0 to 100:", int((occ > 100).sum()), "| pixels kept", int(keep.sum()), "of", H * W)
for nm, m in G:
    k = m & keep; c = np.array([k[b == t].sum() for t in ids]); s = np.array([(black & k)[b == t].sum() for t in ids])
    if k.sum() < 50: print(f"{nm:15s} {k.sum():6d} pixels, too few"); continue
    se = np.nanstd([s[d].sum() / max(c[d].sum(), 1) for d in draw]); print(f"{nm:15s} {k.sum():6d} pixels in {(c > 0).sum():3d} blocks, black {s.sum() / c.sum():.3f} +- {se:.3f}   (all pixels, specked ones too: {m.sum():6d}, high blue {a['white'][m].__gt__(.5).mean():.3f})")
