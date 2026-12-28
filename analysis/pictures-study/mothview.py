"""Draw MOTH (or FEND) as rows of W samples, shrunk sideways, in several columns. Usage: mothview.py OUT.png W SHRINK ROWS_PER_COLUMN FILE..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
out, w, k, rows = sys.argv[1], *map(int, sys.argv[2:5])
x = load(sys.argv[5:]); n = len(x) // w; im = x[:n * w].reshape(n, w, 3)[:, k // 2::k]
im = np.pad(im, ((0, -n % rows), (0, 0), (0, 0))); c = im.reshape(-1, rows, im.shape[1], 3)
print(n, "rows", c.shape, save(np.concatenate([np.pad(a, ((0, 0), (0, 4), (0, 0)), constant_values=255) for a in c], 1) / 255, out))
