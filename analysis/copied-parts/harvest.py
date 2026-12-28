"""HARVEST top left: is the symmetric find the marked rectangle (rows 38 to 137, columns 34 to 151 of the whole picture)?   -> harvest.txt"""
import os, sys; os.environ["CUDA_VISIBLE_DEVICES"] = ""; sys.path[:0] = ["analysis/copied-parts"]
from lib import *; from pics import load
P = load(); out = open(OUT + "harvest.txt", "w")
for n, (a, b, c, e) in {"HARVEST top left, first": (36, 136, 34, 152), "HARVEST top left, second": (18, 68, 17, 76)}.items():
    f, ok, d = P[n]; w = ok.astype(np.float32); z = ((f > 30) - smooth((f > 30).astype(np.float32), w, 4)) * w; z -= z.sum() / w.sum() * w; I = np.zeros(f.shape, bool); I[a:b, c:e] = True
    for t, (g, sr, sc) in {"half turn": (lambda v: v[::-1, ::-1], a + b - 1, c + e - 1), "mirrored left to right": (lambda v: v[:, ::-1], None, c + e - 1)}.items():
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                h, W = f.shape; y, x = np.mgrid[:h, :W]; y2 = (sr + dr - y) if sr is not None else y + dr; x2 = sc + dc - x; k = (y2 >= 0) & (y2 < h) & (x2 >= 0) & (x2 < W); k[k] &= (w[y2[k], x2[k]] > 0); k &= w > 0; r = lambda m: round(float(np.corrcoef(z[y[m], x[m]], z[y2[m], x2[m]])[0, 1]), 3); print(n, t, (dr, dc), "inside the rectangle", r(k & I), "outside", r(k & ~I), file=out)
