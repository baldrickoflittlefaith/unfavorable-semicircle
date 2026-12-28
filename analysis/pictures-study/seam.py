"""Find the true row width from the picture's own left/right edge: at the right width the edge is a straight vertical break.
For every width, columns are compared across a gap; a break shows as a dip. Usage: seam.py LO HI STEP GAP FILE..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
lo, hi, st, gap = map(float, sys.argv[1:5]); gap = int(gap)
px = load(sys.argv[5:]).mean(1); px = np.minimum(px, np.percentile(px, 97)); 
k = np.ones(5) / 5
y = np.convolve(px, k, "same"); y = (y - y.mean()) / y.std()
prod = np.zeros_like(y); prod[:-gap] = (y[:-gap] - y[gap:]) ** 2   # step across the gap, tagged at its start
res = []
for w in np.arange(lo, hi, st):
    c = wrap(prod, w)[:-1].mean(0)
    c = c[:int(w)]; m = np.median(c); s = 1.48 * np.median(np.abs(c - m))
    i = c.argmax(); res.append(((c[i] - m) / s, round(w, 3), int(i)))
for r in sorted(res, reverse=True)[:8]: print("z=%.1f width=%s column=%d" % r)
