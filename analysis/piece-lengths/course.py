"""course.py WORK NAME PARTS : middle and width of the fade in short parts of 40 joins, spread over the video; then one straight line through them = the exact distance."""
import sys, numpy as np, joins as J
W, name, N = sys.argv[1], sys.argv[2], int(sys.argv[3]); p, pos, q, D, r, xs = J.load(name); K = len(pos)-1; T1 = np.arange(-1500, 1501, 10); C = []
for a in np.linspace(3, K-45, N).astype(int):
    E = J.part(p, pos, r, xs, range(a, a+40), T1, M=2300); l, m = np.unravel_index(E.argmin(), E.shape); C.append((a+20, T1[l], J.WID[m], E.min()/E[0, 0]))
A = np.array(C); print(name, "| join, middle of the fade against 5,160 x k, width, misfit left:"); print("  ".join("%d:%+d,%d,%.2f" % tuple(c) for c in A))
def line(A):                                                                       # median of slopes, then least squares on those within 60 samples
    i, j = np.triu_indices(len(A), 1); s = np.median((A[j, 1]-A[i, 1])/(A[j, 0]-A[i, 0])); c = np.median(A[:, 1]-s*A[:, 0]); g = np.abs(A[:, 1]-s*A[:, 0]-c) < 60; f, cv = np.polyfit(A[g, 0], A[g, 1], 1, cov=True); return f, cv[0, 0]**.5, g
f, e, g = line(A); print("  distance %.4f +- %.4f from %d of %d parts; scatter %.1f samples; median width %.0f" % (J.S+f[0], e, g.sum(), len(A), np.std(A[g, 1]-np.polyval(f, A[g, 0])), np.median(A[g, 2])), flush=True)
