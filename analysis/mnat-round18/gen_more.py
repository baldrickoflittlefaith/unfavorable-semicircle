"""gen_more.py: follow-up of test B5. GEN's border against that of other videos of flat colours. Marks in CHECKS.txt.   python -B gen_more.py WORK > gen_more.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, glob, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen18 as g, io, contextlib
D = os.path.dirname(g.F); R = {}
for n in ("GEN", "PORT", "RUN", "NODE", "CFO", "COEF"):
    f = glob.glob(os.path.join(glob.escape(D), "*%s.mp4" % n))[0]; Y, U, V = g.read(f, 60000)
    if Y.shape[1:] != (50, 50): print(n, "other size"); continue
    with contextlib.redirect_stdout(io.StringIO()): o = g.test(n, Y, U, V)
    a, b = o[0][0], o[1][0]; R[n] = [a[:, j].std() / b[:, j].std() for j in range(4)]; print("%-5s %d frames: left over at the border %s, inside %s levels; ratio %s; likeness of border and inside %s" % (n, len(Y), "/".join("%.2f" % a[:, j].std() for j in range(4)), "/".join("%.2f" % b[:, j].std() for j in range(4)), "/".join("%.2f" % v for v in R[n]), "/".join("%.2f" % np.corrcoef(a[:, j], b[:, j])[0, 1] for j in range(4))), flush=True)
o = np.array([R[k] for k in R if k != "GEN"]); print("range of the others by side: " + ", ".join("%.2f to %.2f" % (o[:, j].min(), o[:, j].max()) for j in range(4)) + "; GEN within: " + ", ".join("yes" if o[:, j].min() <= R["GEN"][j] <= o[:, j].max() else "no" for j in range(4)))
