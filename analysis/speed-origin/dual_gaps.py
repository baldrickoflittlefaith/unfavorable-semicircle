"""dual_gaps.py: what stood at the places that the MP4 of DUAL 5 and 9 leaves empty? Run from the project folder: nice PYTHON -B analysis/speed-origin/dual_gaps.py > analysis/speed-origin/dual_gaps.txt
Follow-up of two_formats.py, not planned."""
import glob, sys
import numpy as np
sys.path.insert(0, "analysis/speed-origin")
from two_formats import D, load, times
for k in (5, 9):
    w, m = (glob.glob(f"{D}♐DUAL {k}-*.{e}")[0] for e in ("webm", "mp4")); W = load(w); M = load(m); t = np.rint(times(m) * 30).astype(int); n = t[-1] + 1
    h = np.setdiff1d(np.arange(n), t); g = h[::2]; dist = lambda i, j: np.abs(W[i] - W[j]).mean((1, 2))
    print(f"DUAL {k}: empty {len(h)}, all in pairs {bool((h[1::2] == g + 1).all())}, steps between pairs {np.unique(np.diff(g), return_counts=True)}")
    ev = np.arange(2, n - 2, 2); ctl = np.setdiff1d(ev, g)
    print("  WebM, median distance between a pair and the pair before it: at the empty places %.3f, elsewhere %.3f" % (np.median(dist(g, g - 2)), np.median(dist(ctl, ctl - 2))))
    print("  share of pairs nearly equal to the pair before (under 0.3): empty %.3f, elsewhere %.3f" % ((dist(g, g - 2) < .3).mean(), (dist(ctl, ctl - 2) < .3).mean()))
    print("  WebM, median distance inside a pair: empty %.3f, elsewhere %.3f" % (np.median(dist(g, g + 1)), np.median(dist(ctl, ctl + 1))))
