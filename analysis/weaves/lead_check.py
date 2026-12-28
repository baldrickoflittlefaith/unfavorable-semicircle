"""The lead's own check of the main results. Run from the project folder: nice python3 -B analysis/weaves/lead_check.py PICS.npz > analysis/weaves/lead_check.txt
PICS.npz comes from: python3 -I analysis/speckle/build.py PICS.npz"""
import sys, numpy as np
z = np.load(sys.argv[1]); print({k: z[k].shape for k in z.files})
def dens(a, s, B=50):   # share of lit pixels in blocks, for lines s, s+4, s+8... of a
    g = a.astype(float).max(2) if a.ndim == 3 else a.astype(float); m = g > np.median(g); r = m[s::4]; h = B // 4
    return np.array([[r[i:i+h, j:j+B].mean() for j in range(0, r.shape[1]-B+1, B)] for i in range(0, r.shape[0]-h+1, h)]).ravel()
for k in z.files:
    if any(x in k.upper() for x in ("JALV", "FOND", "LOCK", "BROTHER", "RAPID")):
        for name, a in (("rows", z[k]), ("columns", z[k].swapaxes(0, 1))):
            d = [dens(a, s) for s in range(4)]; c = lambda i, j: np.corrcoef(d[i], d[j])[0, 1]
            print(f"{k:14s} {name:8s} two apart {c(0,2):.2f} {c(1,3):.2f} | neighbours {c(0,1):.2f} {c(1,2):.2f} {c(2,3):.2f}")
