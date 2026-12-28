"""python longer.py : check 4g. The marks after number 700, read from JALVINSACH. Writes longer.txt data to marks-longer.txt (? = unsure)."""
import sys, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): src = open("analysis/harvest-marks/stack.py").read(); exec(src[:src.index("blocks = range")])
B = range(1, 29); D = {b: place(H, b)[1] for b in B}; M = np.array([x[b * 1000 + D[b] - 100:b * 1000 + D[b] + 1100] for b in B]); T = M.sum(0); od, ev = M[::2].sum(0), M[1::2].sum(0)
print("split-half likeness (odd blocks against even), stretches of 40 columns from 100 before H:")
for a in range(0, 1200, 40): print("  columns %5d to %5d: %.2f   never lit %2d of 40, lit in all %d" % (a - 99, a - 60, np.corrcoef(od[a:a + 40], ev[a:a + 40])[0, 1], (T[a:a + 40] == 0).sum(), T[a:a + 40].sum()))
def read(t): return np.where(t <= 1, 1, np.where(t >= 3, 0, -1))
k = read(T[600:800]); h = H[500:]; print("calibration, marks 501 to 700: right %d, wrong %d, unsure %d; errors at" % ((k == h).sum(), ((k != h) & (k >= 0)).sum(), (k < 0).sum()), (np.flatnonzero((k != h) & (k >= 0)) + 501).tolist())
print("columns 701 to 1040, times lit:", T[800:1140].tolist())
print("next block begins at column (1000 + its place - this place):", [1000 + D[b + 1] - D[b] + 1 for b in list(B)[:-1]])
c2 = read(T[800:1140]); print("".join("?01"[v + 1] for v in c2)); open("analysis/harvest-marks/marks-longer.txt", "w").write("".join("?01"[v + 1] for v in c2) + "\n")
