"""coordinator_check.py : written apart from the agent's code. Do the even and odd rows of GOLDEN's bottom strip hold two versions of the white streaks? And are they the streaks of the top right panel?
Only GOLDEN's own frames are read. A place is "white" if all three colours are 200 or more. The density of white places is smoothed over 5 rows of one kind and 13 columns.
Likeness = correlation of densities. Controls: rows 0,4,8.. against 2,6,10.. (same kind), and the same comparisons 13 other pairs of neighbouring row groups elsewhere are not used.
  python -B analysis/moved-rows/coordinator_check.py"""
import sys, numpy as np; sys.path.insert(0, "analysis/moved-rows")
from scipy.ndimage import gaussian_filter, map_coordinates
from pictures import load
P = load(); print([k for k in P if "GOLDEN" in k], {k: P[k].shape for k in P if "GOLDEN" in k})
a = P["GOLDEN strip, first"].astype(float); W = ((a.min(2) >= 200)).astype(float); K = (a[..., 0] >= 0).astype(float)
def dens(rows, cols=slice(0, 400)):
    w, k = W[rows][:, cols], K[rows][:, cols]; s = (1.2, 4); return gaussian_filter(w, s)/(gaussian_filter(k, s)+.02)
def cor(x, y): n = min(len(x), len(y)); return np.corrcoef(x[:n].ravel(), y[:n].ravel())[0, 1]
E, O = dens(slice(0, None, 2)), dens(slice(1, None, 2)); print("white share, even %.3f odd %.3f" % (W[::2, :400].mean(), W[1::2, :400].mean()))
print("even v odd rows, columns 0-399: %.3f" % cor(E, O)); print("control 0,4,8 v 2,6,10: %.3f | 1,5,9 v 3,7,11: %.3f" % (cor(dens(slice(0, None, 4)), dens(slice(2, None, 4))), cor(dens(slice(1, None, 4)), dens(slice(3, None, 4)))))
r = [(cor(E[:, 80:300], O[:, 80+d:300+d]), d) for d in range(-80, 81)]; print("odd rows moved sideways, best:", [(d, round(float(c), 3)) for c, d in sorted(r)[::-1][:6]], "| at 0: %.3f" % r[80][0])
v = [(cor(E[max(0, -s):46-max(0, s), 80:300], O[max(0, s):46+min(0, s), 80:300]), 2*s) for s in range(-25, 26)]; print("odd rows moved up or down (picture rows), best:", [(d, round(float(c), 3)) for c, d in sorted(v)[::-1][:6]])
b = [(cor(E[max(0, -s):46-max(0, s), 80:300], O[max(0, s):46+min(0, s), 80+d:300+d]), 2*s, d) for s in range(-20, 21) for d in range(-80, 81)]; print("both ways, best (likeness, rows, columns):", [(round(float(c), 3), y, x) for c, y, x in sorted(b)[::-1][:6]])
