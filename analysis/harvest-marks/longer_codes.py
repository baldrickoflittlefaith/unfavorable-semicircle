"""python longer_codes.py : the codes of check 5 on the longer pattern: H and marks 701 to 975 from JALVINSACH (unsure = black)."""
import sys, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
import codes
e = open("analysis/harvest-marks/marks-longer.txt").read().strip()[:275]; E = np.array([c == "1" for c in e], np.int8); P = np.r_[H, E]; r = np.random.default_rng(12); print("unsure:", e.count("?"), "| new marks: white %.2f, changes %d in 275, longest run %d" % (E.mean(), (E[1:] != E[:-1]).sum(), runs(E).max()))
for nm, X in (("marks 1 to 975", P), ("marks 701 to 975", E)):
    B = np.stack([shufB(X, r) for _ in range(1000)]); J = codes.Judge(B); m, w = J.top(X[None]); print("%s: best %.2f units (%s) | 1,000 shuffles B: middle %.2f, highest %.2f, as high %d | needed %.2f" % (nm, m[0], w[0], np.median(J.sh), J.sh.max(), (J.sh >= m[0]).sum(), J.sh.max() + 1))
def ac(x): x = x - x.mean(); return max((float((x[k:] * x[:-k]).sum() / (x @ x) * len(x) / (len(x) - k)), k) for k in range(12, 700))
q = ac(P); s = [ac(shufB(P, r))[0] for _ in range(1000)]; print("marks 1 to 975, likeness to itself, best of shifts 12 to 699: %.3f at %d | shuffles: middle %.3f, highest %.3f, as high %d" % (q[0], q[1], np.median(s), max(s), sum(v >= q[0] for v in s)))
t = max((abs(np.corrcoef(E, h[i:i + 275])[0, 1]), i + 1, n) for n, h in (("as it is", H), ("backwards", H[::-1])) for i in range(426)); s = [max(abs(np.corrcoef(b, h[i:i + 275])[0, 1]) for h in (H, H[::-1]) for i in range(426)) for b in (shufB(E, r) for _ in range(100))]; print("new marks against every stretch of H: best phi %.2f at %d %s | 100 shuffles: highest %.2f" % (*t, max(s)))
