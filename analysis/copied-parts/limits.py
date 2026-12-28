"""Control to addition B: the faintest whole copy that is found by single pixels   -> limits.tsv"""
import sys; names = sys.argv[1:]; sys.path[:0] = ["analysis/copied-parts"]
from whole import *
lim = {l.split("\t")[0]: max(float(v) for v in l.split("\t")[14:16]) for l in open(OUT + "whole.tsv") if l.split("\t")[1] == "pixels"}
for name in names:
    f, ok, d = P[name]; k = ok.astype(np.float32); h, w = f.shape; rng = np.random.default_rng(3); res = []
    for share in (.5, .25, .12, .06):
        hit = 0
        for _ in range(8):
            p = A8[1 + rng.integers(7)]; t, u = turned(f, k, p); dy, dx = int(rng.integers(-h // 4, h // 4)), int(rng.integers(-w // 4, w // 4)); g = f.copy(); H, W = t.shape; oy, ox = (h - H) // 2 + dy, (w - W) // 2 + dx
            y0, y1, x0, x1 = max(0, oy), min(h, oy + H), max(0, ox), min(w, ox + W); c = t[y0 - oy:y1 - oy, x0 - ox:x1 - ox]; m = (u[y0 - oy:y1 - oy, x0 - ox:x1 - ox] > 0) & (rng.random(c.shape) < share); g[y0:y1, x0:x1][m] = c[m]
            x = (g > 30).astype(np.float32) if d else g.astype(np.float32); z = (x - smooth(x, k, 4)) * k; z = (z - z.sum() / k.sum()) * k; R = heights(z, k, z, k, A8); r = R[0]; true = np.array([oy + (H - h) / 2, ox + (W - w) / 2]); q, s = inverse((0, 0, p, tuple(true)))
            hit += any(r[2] == a and abs(np.array(r[3]) - b).max() <= 1.01 for a, b in ((p, true), (q, s))) and r[0] > lim[name] and r[0] >= 1.25 * second(R, z.shape)[0]
        res.append(hit)
    print(name, *res, sep="\t", flush=True); print(name, *res, sep="\t", file=open(OUT + "limits.tsv", "a"))
