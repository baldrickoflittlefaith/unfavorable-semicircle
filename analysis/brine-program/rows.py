"""rows.py DIR: the function table, row by row. The band above 2,400 Hz is missing from the sound; it is a slow wave with changing sign from value to value, and the zero places (3, 7, 11) show it directly. It is put back. Saves table.npy: rows x 12, levels 0-255, BRINE 3 then BRINE 0."""
import sys, numpy as np
D = sys.argv[1]
def fix(nm, a, b, w):
    u = np.load(f"{D}/{nm}_f.npy").astype(float)[:900000]; off = 1; n = len(u); i = np.arange(n); z = ((i-off) % 4 == 3); k = np.hanning(2*w+1); s = np.where(i % 2 == 0, 1, -1); m = np.convolve(np.where(z, u*s, 0), k, "same")/np.convolve(z.astype(float), k, "same"); y = u-m*s
    return y[off+12*a:off+12*b].reshape(-1, 12)
def rep(q):
    x, y = q[:-1, 4], q[1:, 0]; f = lambda x: 1.48*np.median(abs(x-np.median(x))); return "end-begin %.1f %.1f %.1f" % tuple(f(q[:-1, 4+j]-q[1:, j]) for j in range(3))+" likeness %.3f" % np.corrcoef(x, y)[0, 1]+" zeros %.1f" % q[:, [3, 7, 11]].std()
for w in (6, 10, 14, 18, 24, 32, 48, 80, 160): print("window", w, rep(fix("BRINE_3", 56000, 74000, w)))
w = int(sys.argv[2]) if len(sys.argv) > 2 else 18
A = fix("BRINE_3", 31000, 74995, w); B = fix("BRINE_0", 0, 9500, w)
for nm, q, st in (("BRINE 3", A, 31000), ("BRINE 0", B, 0)):
    for a in range(0, len(q)-400, 1500 if st else 700): p = q[a:a+700]; print(nm, a+st, "means", p.mean(0).round(0).astype(int).tolist(), "middle of 2,6,10", np.median(p[:, [2, 6, 10]], 0).round(0).astype(int).tolist())
np.save(f"{D}/table.npy", np.r_[A, B].astype("f4"))
