"""Where the 834 colours missing from MOTH 47 belong: tests, for the videos after 45, whether the stream runs on from 47's early end or
restarts on the 500,000 grid, and lists the places that misfit by more than 20 levels."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from model import *
C = np.load(TMP + "/chart.npy").reshape(-1, 3)
for k in (45, 47, 48, 49, 50, 51, 55):
    x = moth(k)[:500000]; r = []
    for off in (0, -834): d = np.abs(x - C[place(k * 500000 + off + np.arange(len(x)))[0]]).max(1); r.append((off, "mean %.3f" % d.mean(), "over 20: %d" % (d > 20).sum(), "at", np.flatnonzero(d > 20)[[0, -1]].tolist() if (d > 20).any() else None))
    print(k, len(x), *r)
q = C.reshape(99, 99, 3); r, c = np.mgrid[0:99, 0:99].astype(float); A = np.stack([np.ones(9801), r.ravel(), c.ravel()], 1); E = C - A @ np.linalg.lstsq(A, C, rcond=None)[0]; e = np.abs(E).max(1); i = e.argsort()[::-1][:8]
print("largest chart leftovers (row, column, size)", [(int(a // 99), int(a % 99), round(float(e[a]), 2)) for a in i]); print("moth 47 first/last colours", moth(47)[[0, -1]].tolist(), "48 first", moth(48)[[0, 833, 834, 840]].tolist())
