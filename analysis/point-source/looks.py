"""Which corners do faces close together in POINT's list share?   nice PYTHON -B analysis/point-source/looks.py WORK > analysis/point-source/looks.txt"""
import numpy as np, sys, warnings; warnings.simplefilter("ignore")
Q = np.load(sys.argv[1] + "/Q.npy"); n = len(Q)
def sh(L, i, j, m, p): d = np.abs(Q[L:, j] - Q[:n - L, i]).max(1)[p::m]; d = d[np.isfinite(d)]; return (d < 1.1).mean()
for m in (1, 2, 3, 4):
    for p in range(m):
        for L in (1, 2, 3): print(f"face number {p} in {m}, face + {L}: corner of the first (rows 1-4) equal to corner of the second (columns 1-4)", [[round(float(sh(L, i, j, m, p)), 2) for j in range(4)] for i in range(4)])
s = np.linalg.norm(np.diff(Q.mean(1), axis=0), axis=1)
for m in (2, 3, 4, 5, 6, 7, 8, 16, 64): print("step between middles by phase in", m, [round(float(np.nanmean(np.minimum(s[p::m], 20))), 2) for p in range(min(m, 32))])
e = np.linalg.norm(np.roll(Q, -1, 1) - Q, axis=2)
for m in (1, 4): print("length of sides 1-2 2-3 3-4 4-1, by phase in", m, [np.nanmean(e[p::m], 0).round(2).tolist() for p in range(m)])
