"""coordinator_check.py : written apart. Does the bottom right panel of GOLDEN go on below row 673, into the strip? And the bottom left one?
Only bright dots (one colour 200 or more) are used, which leaves out DUAL's dark ones. Density per 1 row block of 8 rows, smoothed over 9 columns.
For a border at row y the 8 rows above are correlated with the 8 below, along the columns of one half. This is done for every y from 600 to 740, so the strip's edge can be compared with other places.
Control: the same with the lower rows slid sideways by 20 to 360 columns (share of slides that do as well)."""
import sys, numpy as np; sys.path.insert(0, "analysis/moved-rows")
from scipy.ndimage import gaussian_filter1d
from pictures import load
g = load()["GOLDEN"].astype(float); b = (g.max(2) >= 200).astype(float); print("share of bright places by rows, left | right half")
for a in range(600, 768, 12): print("  rows %d-%d: %.3f | %.3f" % (a, a+11, b[a:a+12, :384].mean(), b[a:a+12, 386:].mean()))
def like(y, c, s=0, n=8):
    u, v = b[y-n:y, c].mean(0), b[y:y+n, c].mean(0); u, v = gaussian_filter1d(u, 3), gaussian_filter1d(np.roll(v, s), 3); return np.corrcoef(u, v)[0, 1]
ys = [612, 624, 636, 648, 660, 670, 672, 674, 675, 676, 678, 680, 684, 696, 708, 720, 732, 744, 756]
for nm, c in (("left", slice(0, 384)), ("right", slice(386, 769))):
    print(nm, "half: likeness of the 8 rows above and below a border at row"); print("  ", " ".join("%d:%.2f" % (y, like(y, c)) for y in ys))
    sl = np.array([like(675, c, s) for s in range(20, 361)]); print("   at 675, slides that do as well: %.3f, median slide %.2f" % ((sl >= like(675, c)).mean(), np.median(sl)))
    far = [like(y, c) for y in range(560, 660)]; print("   inside the panel (borders 560 to 659): median %.2f, lowest tenth %.2f" % (np.median(far), np.quantile(far, .1)))
