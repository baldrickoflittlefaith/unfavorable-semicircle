"""The lead's own check that GOLDEN's bottom strip is DUAL. No formula: each coloured dot is guessed from the five dots of other rows whose DUAL pixel is nearest in colour. Rows are split in blocks of 8.
nice python3 -B analysis/woven-sources/lead_check.py PICS.npz > analysis/woven-sources/lead_check.txt"""
import sys, numpy as np
from scipy.spatial import cKDTree
Z = np.load(sys.argv[1]); G = Z["GOLDEN-2022"].astype(int); D = Z["DUAL"].astype(float); print(G.shape, D.shape)
C = np.array([(128, 0, 0), (128, 0, 128), (128, 128, 128), (128, 128, 0)]); y, x = np.mgrid[676:762, 0:769]; v = G[676:762]; lab = np.full(y.shape, -1)
for i, c in enumerate(C): lab[np.abs(v - c).max(2) <= 1] = i
k = (lab >= 0) & ~((y % 2 == 1) & (x % 2 == 1)); y, x, l = y[k], x[k], lab[k]; h = (y // 8) % 2; print("dots", len(l), np.bincount(l))
def score(dy, dx=0, flip=False):
    a = y + dy; b = (768 - x if flip else x) + dx; ok = (a >= 0) & (a < 769) & (b >= 0) & (b < 769); X = D[a[ok], b[ok]]; L = l[ok]; H = h[ok]; r = []
    for t in (0, 1): n = cKDTree(X[H != t]).query(X[H == t], 5)[1]; r.append((np.array([np.bincount(q, minlength=4).argmax() for q in L[H != t][n]]) == L[H == t]).mean())
    return np.mean(r)
print("in place %.3f | flipped %.3f" % (score(0), score(0, flip=True))); print("a few rows away", {d: round(score(d), 3) for d in (-4, -2, -1, 1, 2, 4)}); print("a few columns away", {d: round(score(0, d), 3) for d in (-30, -4, -1, 1, 4, 30)})
s = {d: score(d) for d in range(-676, 8, 9) if abs(d) >= 10}; b = max(s, key=s.get); print(len(s), "places 10 or more rows away: best %.3f at %d, middle %.3f" % (s[b], b, np.median(list(s.values()))))
