"""The last three MOTH videos (52, 53, 54), which model.py had not seen. The chart is learned from MOTH 0 to 10 only, then used to predict them.
Control: the same prediction made from the wrong moment (100,000 colours late).   Run: python3 -I analysis/ramps/moth_last.py"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from model import *
S = np.zeros((9801, 3)); N = np.zeros(9801)
for k in range(11):
    x = moth(k)[:500000].astype(float); p, _ = place(start(k) + np.arange(len(x))); N += np.bincount(p, minlength=9801)
    for c in range(3): S[:, c] += np.bincount(p, x[:, c], 9801)
C = S / np.maximum(N, 1)[:, None]; print("chart places never seen in 0 to 10:", int((N == 0).sum()))
for k in (52, 53, 54):
    x = moth(k)[:500000].astype(float)
    for name, off in (("right moment", 0), ("wrong moment", 100000)):
        p, _ = place(start(k) + off + np.arange(len(x))); ok = N[p] > 0; d = np.abs(x - C[p]).max(1)[ok]
        print("MOTH", k, name, "colours", int(ok.sum()), "mean misfit %.2f" % d.mean(), "over 8:", int((d > 8).sum()), "over 20:", int((d > 20).sum()))
