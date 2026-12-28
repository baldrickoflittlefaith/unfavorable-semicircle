"""Shape of the rhythms: steps folded at 4 and 16 pixels of a source 907 wide and 905 high, and fine frequencies with errors.  python3 -B analysis/brill-small/fold.py"""
import sys, numpy as np; sys.path.insert(0, "analysis/brill-small")
from model import *; from lib import posted, luma, public
P = posted(); Y = luma(P); sat = P.max(2) - P.min(2); rng = np.random.default_rng(1)
def fit(S, lo, hi):   # S: rows x gaps; frequency by least squares, error by 40 blocks drawn again
    fs = np.arange(lo, hi, 2e-6); E = np.exp(-2j * np.pi * np.outer(fs, np.arange(S.shape[1])))
    b = np.array([x.mean(0) for x in np.array_split(S, 40)]); f0 = fs[np.abs(E @ clean(b.mean(0), n8=False)[0]).argmax()]
    r = [fs[np.abs(E @ clean(b[rng.integers(0, 40, 40)].mean(0), n8=False)[0]).argmax()] for _ in range(100)]; return f0, np.std(r)
def tile(v, lo, hi): return fit(v, lo, hi)
for n, A, C, N in (("columns", Y, sat, 907), ("rows", Y.T, sat.T, 905)):
    S = (np.abs(np.diff(A, axis=1)) > 12).astype(float); L = np.minimum(C, 120).astype(float)
    for what, X, k in (("steps of brightness, blocks of 4", S, 4), ("steps of brightness, blocks of 16", S, 16), ("colour, blocks of 16", L, 16)):
        f, e = fit(X, .9 / k - .0015, .9 / k + .0105 / k * 2 + .001); print("%-8s %-34s frequency x %2d x 1000 = %.2f +- %.2f px" % (n, what, k, f * k * 1000, e * k * 1000))
    p = S.mean(0); p = p - np.convolve(np.pad(p, 15, "reflect"), np.ones(31) / 31, "valid"); u = (np.arange(999) + 1) * N / 1000      # place of the gap in the source
    for k, w in ((4, 16), (16, 32)): b = np.floor((u % k) / k * w).astype(int); print("  steps folded at %2d source pixels:" % k, " ".join("%+.3f" % p[b == i].mean() for i in range(w)))
    q = L.mean(0)[1:]; q = q - np.convolve(np.pad(q, 15, "reflect"), np.ones(31) / 31, "valid"); u = (np.arange(999) + 1.5) * N / 1000; b = np.floor((u % 16) * 2).astype(int); print("  colour folded at 16 source pixels:", " ".join("%+.1f" % q[b == i].mean() for i in range(32)))
