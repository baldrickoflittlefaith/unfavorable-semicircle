"""B: do the ten dots of BRILL B follow the rule of BRILL's dots? nice PYTHON -B analysis/brill-page/brill_b_dots.py > analysis/brill-page/brill_b_dots.txt"""
import numpy as np, itertools
S = [(1,23),(14,12),(15,38),(19,26),(24,49),(32,0),(42,42),(43,36),(45,0),(48,24)]          # row, column, from analysis/mnat-round2/links/rings2.py
MID = "yellow red white red magenta red black yellow magenta white".split()               # colour of the middle pixel, rings2.txt
G = (31, 126, 115); C = dict(zip("black blue green cyan red magenta yellow white".split(), itertools.product((0, 1), repeat=3)))
z = np.load("analysis/brill-dots/dots.npz"); p = z["place"].astype(int); v = np.repeat(np.arange(len(z["num"])), z["count"])
assert len(v) == len(p)
M = np.zeros((len(z["num"]), 2500), bool); M[v, p] = 1
def f(q):
    r, c = q // 50, q % 50; d = np.hypot(r[:, None] - r, c[:, None] - c); d[np.diag_indices(10)] = 99; n = M[:, q].sum(1)
    return n.max(), (n >= 2).sum(), (n >= 3).sum(), r.mean(), c.mean(), d.min(), ((r == 0) | (r == 49) | (c == 0) | (c == 49)).sum()
g = np.random.default_rng(1); q = np.array([50 * r + c for r, c in S]); real = f(q); T = np.array([f(g.choice(2500, 10, replace=False)) for _ in range(2000)])
print(len(M), "BRILL videos,", len(p), "dots; 2,000 random sets of ten places")
for k, n in enumerate(("most places shared with one video", "videos sharing 2 or more", "videos sharing 3 or more", "mean row", "mean column", "least distance of two dots", "dots on the edge")):
    t = T[:, k]; print(f"  {n}: BRILL B {real[k]:.2f}; random: middle {np.median(t):.2f}, middle 99% {np.percentile(t, .5):.2f} to {np.percentile(t, 99.5):.2f}; at least as high in {np.mean(t >= real[k]):.3f}, as low in {np.mean(t <= real[k]):.3f}")
m = np.array([C[k] for k in MID]); print("dots stronger than the ground in red, green, blue:", m.sum(0), "; random red, green and blue would give", np.round([10 * (255 - a) / 256 for a in G], 1))
grey = {tuple(int(v > a) for a in G) for v in range(256)}; print("middles that a grey dot cannot give:", sum(tuple(a) not in grey for a in m), "of 10. That a black dot cannot give:", int((m.sum(1) > 0).sum()), "of 10")
