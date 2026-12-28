"""CLEAN: is the move (0, 50) a copy, or do level streaks slide along themselves? Rows 192 to 288, columns 24 to 144.   -> clean.txt"""
import numpy as np
a = np.load("analysis/leaning/clean-32768.npy"); ok = a.min(2) >= 0; L = (a.max(2) > 30).astype(float); L[~ok] = np.nan; P = L[192:288, 24:144]
def like(d, e=0, own=False):
    p, q = P, L[192 + e:288 + e, 24 + d:144 + d]
    if own: p, q = p - np.nanmean(p, 1, keepdims=True), q - np.nanmean(q, 1, keepdims=True)
    k = np.isfinite(p + q); return np.corrcoef(p[k], q[k])[0, 1]
with open("analysis/copied-parts/clean.txt", "w") as f:
    for n, own in (("pixels", False), ("pixels less the mean of their row", True)): print(n, "| steps 30 to 74 along the row:", *[f"{d}:{like(d, 0, own):.3f}" for d in range(30, 76, 2)], "| 49:%.3f 50:%.3f 51:%.3f 53:%.3f 54:%.3f 55:%.3f" % tuple(like(d, 0, own) for d in (49, 50, 51, 53, 54, 55)), "| highest of steps 30 to 200:", sorted(((round(like(d, 0, own), 3), d) for d in range(30, 200)), reverse=True)[:4], file=f)
