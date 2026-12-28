"""coordinator_check.py : written apart. Do BROTHER's "/" lines cross the left-right edge as a layer 511 wide (same row) or as a tiled square (one row lower)?
The picture is made here from the frame colours. Slow brightness is removed with a 9 x 9 mean. For each row r the 10 pixels up the line from (r, 0) are averaged, and so are the 10 pixels down the line from (r+s, 511); the two lists are correlated for s = -6..6.
The same is done at 60 cuts inside the picture, where the true step is 1: this is what a line that simply goes on gives. Rolled by one row, it stands for the layer (step 0)."""
import sys, numpy as np; sys.path.insert(0, "analysis/brother-layers")
from scipy.ndimage import uniform_filter
import lean
p = lean.picture().astype(float); g = p.mean(2) if p.ndim == 3 else p; h = g-uniform_filter(g, 9)
def cut(h, c, s, n=10):      # c: column right of the cut
    r = np.arange(20, 480); j = np.arange(n); a = np.mean([h[r-k, (c+k) % 512] for k in j], 0); b = np.mean([h[r+s+k, (c-1-k) % 512] for k in j], 0); return np.corrcoef(a, b)[0, 1]
print("picture", g.shape); print("edge:", " ".join("%d:%.3f" % (s, cut(h, 0, s)) for s in range(-6, 7)))
inner = np.array([[cut(h, c, s) for s in range(-6, 7)] for c in range(30, 490, 8)]); print("mean of %d inner cuts:" % len(inner), " ".join("%d:%.3f" % (s, v) for s, v in zip(range(-6, 7), inner.mean(0)))); print("inner cuts whose best step is 1: %d of %d" % ((inner.argmax(1) == 7).sum(), len(inner)))
for a, b in ((20, 180), (180, 256), (256, 320), (320, 480)):
    r = np.arange(a, b); j = range(10); A = np.mean([h[r-k, k] for k in j], 0); print("rows", a, "to", b, " ".join("step %d: %.2f" % (s, np.corrcoef(A, np.mean([h[r+s+k, 511-k] for k in j], 0))[0, 1]) for s in (0, 1, 2)))
