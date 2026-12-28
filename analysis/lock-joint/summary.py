"""summary.py FILE.txt ... : for each candidate, passages eligible at several shares and how many were found."""
import sys, numpy as np
for f in sys.argv[1:]:
    r = np.atleast_2d(np.loadtxt(f)); names = open(f[:-4] + ".names").read().split("\n") if __import__("os").path.exists(f[:-4] + ".names") else []
    print(f.split("/")[-1])
    for c in np.unique(r[:, 0]).astype(int):
        q = r[r[:, 0] == c]; o = []
        for th in (0, .02, .05, .1): e = q[q[:, 6] >= th]; o.append(f">={th}: {int(e[:, 7].sum()):2d} of {len(e):2d}")
        e = q[q[:, 6] >= .05]; print(f"   {(names[c] if c < len(names) else str(c)):20s}", " | ".join(o), "| at 0.05: median gain %.3f, best wrong place %.3f, other program %.3f" % tuple(np.median(e[:, 2:5], 0)) if len(e) else "")
