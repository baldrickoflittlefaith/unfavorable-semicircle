"""SLIM 0 alone, SLIM 3 turned back, and the two averaged.   nice PYTHON -B analysis/turned-shapes/slim_figure.py"""
import sys; sys.path[:0] = ["analysis/turned-shapes", "analysis/diagrams-sound"]; from common import *; from look import *
A, B = raw("series/slim-0").astype(float), raw("series/slim-3").astype(float); A, B = A[:len(B) - 5850], B[5850:]; a, b = A - A.mean(0), B - B.mean(0); u, s, vt = np.linalg.svd(b.T @ a); b = b @ (u @ vt); m = (a + b) / 2; v = np.linalg.svd(m, full_matrices=False)[2]
f, ax = plt.subplots(1, 3, figsize=(27, 11.5)); f.subplots_adjust(left=.01, right=.99, top=.86, bottom=.01, wspace=.03)
for x, q, t, c in zip(ax, (a, b, m), ("SLIM 0", "SLIM 3, turned back 51 degrees", "The two averaged"), (DIM, DIM, ORANGE)): x.scatter(*(q @ v.T)[:, :2].T, s=5, lw=0, c=c, alpha=.8); bare(x); x.set_aspect("equal"); x.set_xlim(-85, 85); x.set_ylim(-85, 65); x.set_title(t, fontsize=34, pad=18)
f.savefig("analysis/turned-shapes/slim-averaged.png", dpi=55)
