"""A second program, written separately: do the pixels that LOCK's video lacks carry the quarter turn in the copy of 2022?
Uses only the copy, and the rule for the lost pixels (frame k shows pixel floor(38 k / 30 + s)). Ranks instead of values, so no single bright pixel can decide.
python3 -B analysis/turned-cause/lead_check.py COPY.png   -> lead_check.txt"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import median_filter
from scipy.stats import rankdata
a = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float); assert a.shape == (250, 250, 3), a.shape
for s in (0.0, 0.35, 0.7):
    shown = np.zeros(62500, bool); k = np.floor(38 * np.arange(49342) / 30 + s).astype(int); shown[k[k < 62500]] = True
    lost = ~shown.reshape(250, 250); print("start", s, "lost", lost.sum())
    for name, d in (("red-green", a[..., 0] - a[..., 1]), ("green-blue", a[..., 1] - a[..., 2])):
        z = d - median_filter(d, 5)
        def like(moved, m): x, y = rankdata(z[m]), rankdata(moved[m]); return np.corrcoef(x, y)[0, 1]
        q, lq = np.rot90(z), np.rot90(lost); both = lost & lq; one = lost ^ lq
        rng = np.random.default_rng(1); other = []
        for _ in range(400):
            dy, dx = rng.integers(-30, 31, 2)
            if (dy, dx) == (0, 0): continue
            m = np.roll(lq, (dy, dx), (0, 1)) & lost; other.append(like(np.roll(q, (dy, dx), (0, 1)), m))
        h = np.rot90(z, 2)
        print("  %-10s both lost %.3f (%d pixels, chance %.3f) | one lost %.3f | none lost %.3f | half turn, both lost %.3f | both lost at 400 other moves: highest %.3f, spread %.3f" % (name, like(q, both), both.sum(), both.sum() ** -.5, like(q, one), like(q, ~lost & ~lq), like(h, lost & np.rot90(lost, 2)), max(other), np.std(other)))
