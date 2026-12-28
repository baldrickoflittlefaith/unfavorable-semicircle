"1a, change 1: does the picture under the mask move with it?   PY -B analysis/jalvinsach-whole/content_moves.py > .../content_moves.txt"
import sys; sys.path.insert(0, "analysis/jalvinsach-whole")
from common import *
from scipy.ndimage import gaussian_filter
g = np.random.default_rng(2); sk = np.flatnonzero(GRID).tolist() + LINES; s, _ = shifts(skip=sk); s = s[:43]; ok0 = np.ones(1000); ok0[sk] = 0
black = np.stack([1 - np.roll(np.tile(H, 4), k)[700:1700] for k in s]) * ok0
def back(X, d): return np.stack([np.roll(x, -int(round(k))) for x, k in zip(X, d)])
def like(X, d):
    n, w = back(X * black, d), back(black, d); a = (n * w).sum() / w.sum(); K = lambda Z: gaussian_filter(Z, (2, 5), mode=("constant", "wrap"))
    k0 = np.zeros((9, 1)); k0[4] = 1; c = gaussian_filter(k0, (2, 0), mode="constant")[4, 0]; own = lambda Z: gaussian_filter(Z, (0, 5), mode="wrap") * c   # the row itself left out
    p = (K(n) - own(n) + a * .02) / (K(w) - own(w) + .02); p = np.clip(p, 1e-4, .95); return (n * np.log(p) + (w - n) * np.log(1 - p)).sum(), p
for nm, X in (("MID", MID[1:44].any(2).astype(float)), ("HIGH", HIGH[1:44].any(2).astype(float)), ("LIT", lit[1:44].astype(float))):
    A = np.arange(-1.5, 1.51, .1); L = np.array([like(X, a * s)[0] for a in A]); k = L.argmax(); C = np.array([like(X, g.permutation(s))[0] for _ in range(1000)])
    print(f"{nm}: likelihood by a, less that at a = 0:", " ".join(f"{a:.1f}:{x - L[15]:.0f}" for a, x in zip(A, L))); print(f"   highest at a = {A[k]:.1f}; at a = 1 {L[25]-L[15]:.0f}, 1,000 orders of the shifts at most {C.max()-L[15]:.0f}, middle {np.median(C)-L[15]:.0f}")
    if nm == "LIT":
        P = like(X, s)[1]
        for t, real in (("planted, moved with the mask", s), ("planted, standing still", 0 * s)):
            Y = (g.random(P.shape) < np.stack([np.roll(x, k) for x, k in zip(P, real)])).astype(float) * black; L = np.array([like(Y, a * s)[0] for a in A]); print(f"   {t}: highest at a = {A[L.argmax()]:.1f}, by {L.max() - L[15]:.0f} over a = 0")
