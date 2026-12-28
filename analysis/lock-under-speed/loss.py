"""loss.py : what half a step of speed costs, measured on the pieces themselves."""
from engine import *
X = dec(LOCK, 2, 0, 62)
for side in ("right", "left", "pulse"):
    S = SIDE[side]; o = []
    for nm, a, z in pieces(X[:, S["c"]], S, side, decoy=0):
        t = np.arange(len(z)); m = len(z)/2; b = 0
        for sh in range(-240, 241, 6): b = max(b, cor(z, np.interp((t-m)*(1+S["step"]/2)+m+sh, t, z)))
        o.append(round(b, 3))
    print(side, "likeness left at half a step", o)
