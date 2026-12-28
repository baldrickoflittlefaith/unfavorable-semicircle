"""Which two frames of a FEND video follow the rhythm of three: the last two, or the first two? Rule in CHECKS.txt.   nice PYTHON -B analysis/fend-page/v2/surplus.py WORK > analysis/fend-page/v2/surplus.txt"""
import sys, numpy as np; sys.path.insert(0, "analysis/dual-faces"); from decode import rgb
F = [rgb(np.load(f"{sys.argv[1]}/fend-{v}-webm.npy")).astype(float) for v in range(20)]; st = [np.log(((f[1:] - f[:-1]) ** 2).sum(1) + .05) for f in F]      # st[v][j-1]: the step into frame j
between = lambda v, j: (50000 * v + j - 2) % 3 == 0          # frame j is the first corner sent of a square, so the step into it lies between two squares
def score(steps): b = np.array([between(v, j) for v, j in steps]); x = np.array([st[v][j - 1] for v, j in steps]); return x[b].mean() - x[~b].mean(), int(b.sum()), int((~b).sum())
E = [(v, j) for v in range(2, 20) for j in (50000, 50001)]; S = [(v, j) for v in range(2, 20) for j in (1, 2)]; r = np.random.default_rng(0)
D = np.array([score([(v, j) for v in range(2, 20) for k in [3 * r.integers(5, 16660)] for j in (50000 - k, 50001 - k)])[0] for _ in range(2000)])      # moved by whole squares, so the places in the square are the same
print("draws elsewhere: 5th hundredth %.2f, middle %.2f, 95th %.2f; share under 0: %.3f" % (*np.quantile(D, [.05, .5, .95]), (D < 0).mean()))
for n, x in (("E, into frames 50,000 and 50,001", E), ("S, into frames 1 and 2", S)): s = score(x); print("%-34s between less inside %.2f (%d between, %d inside) | rank among the draws %.3f" % (n, *s, (D < s[0]).mean()))
