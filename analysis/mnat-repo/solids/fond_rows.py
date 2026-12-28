"""FOND, only the pixels with all three numbers (12 or more): is the direction of a colour nearer to that of the pixel above, or to that of its neighbours in the list? Run: python3 fond_rows.py"""
import numpy as np
from fond_load import colours
c = colours(); ok = (c >= 12).all(1); u = c / np.linalg.norm(c, axis=1, keepdims=True).clip(1e-9); rng = np.random.default_rng(0)
print("pixels with three numbers: %d; with one or two switched off (under 6): %d; between: %d" % (ok.sum(), (c < 6).any(1).sum(), len(c) - ok.sum() - (c < 6).any(1).sum()))
for d in (1, 2, 3, 6, 12, 50, 100, 198, 199, 200, 201, 202, 400): k = ok[d:] & ok[:-d]; print("  %4d places on: median angle %.2f degrees, %d pairs" % (d, np.degrees(np.median(np.arccos(np.clip((u[d:][k] * u[:-d][k]).sum(1), -1, 1)))), k.sum()))
w = np.where(ok)[0]; p = rng.permutation(w); print("  any two pixels: %.2f" % np.degrees(np.median(np.arccos(np.clip((u[w] * u[p]).sum(1), -1, 1)))))
z = np.load(__import__("sys").argv[1] + "/fond-fill.npz") if len(__import__("sys").argv) > 1 else None
if z is not None:
    f = z["box"]; P = np.stack([f // 4096, f // 64 % 64, f % 64], -1) + .5 - np.array([1.25, 1.5, 1.4]); r = np.linalg.norm(P, axis=2)[:, [0, 1, 2, 2, 3, 0]]; g = c.reshape(-1, 6, 3)[z["face"]]; k = (g >= 12).all(2); b = np.linalg.norm(g, axis=2)
    print("brightness, which was not used, against the distance found: likeness %.3f over %d colours; with the squares exchanged at random %.3f" % (np.corrcoef(b[k], r[k])[0, 1], k.sum(), np.corrcoef(b[k], r[rng.permutation(len(r))][k])[0, 1]))
