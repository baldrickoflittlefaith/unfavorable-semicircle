# The measure. A map (dots at each of 2,500 places) is evened by rows, columns and, inside each coding block of 16 x 16,
# by the 16 places of the 4 x 4 grid; the average map of other videos is taken
# away; the 200 fullest of the inner 48 x 48 places are marked. Value: how many of its eight neighbors a marked place has marked, on average.
import numpy as np
from scipy.ndimage import convolve
R, C = np.divmod(np.arange(2500), 50)
X = np.array([np.ones(2500)] + [(R == k) * 1. for k in range(1, 50)] + [(C == k) * 1. for k in range(1, 50)] + [((R // 16 == i) & (C // 16 == j) & (R % 4 == a) & (C % 4 == b)) * 1. for i in range(4) for j in range(4) for a in range(4) for b in range(4)]).T
Q = X @ np.linalg.pinv(X)
def even(M):
    M = np.asarray(M, float).ravel(); y = np.log(np.maximum(M / M.mean(), .02)); y = np.clip(y, *np.quantile(y, [.005, .995])); return y - Q @ y
def views(H):                                                # whole video, then the six halves
    h = H.astype(float); s = np.arange(len(h)); m = len(h) // 2
    return [h.sum((0, 1)), h[:, 0].sum(0), h[:, 1].sum(0), h[s % 2 == 0].sum((0, 1)), h[s % 2 == 1].sum((0, 1)), h[:m].sum((0, 1)), h[m:].sum((0, 1))]
def clear(y, back):                                          # takes the average evened map of other videos away
    b = back - back.mean(); return (y - (y @ b) / (b @ b) * b).reshape(50, 50)[1:49, 1:49]
def top(z, n=200): return z >= np.sort(z.ravel())[-n]
def value(z):
    t = top(z); return (convolve(t.astype(int), np.ones((3, 3), int), mode='constant') - 1)[t].mean()
