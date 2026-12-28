"""A second program, written separately from rhythm.py and rows2.py.  python3 -B analysis/brill-genuine/lead_check.py > analysis/brill-genuine/lead_check.txt"""
import sys, numpy as np; sys.path.insert(0, "analysis/brill-genuine")
from lib import public, posted; from PIL import Image; from scipy.stats import rankdata
im = Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg"); im.draft("YCbCr", im.size); Y = np.asarray(im.convert("YCbCr"))[..., 0].astype(float)
def profile(parts):   # list of step pictures (masked with nan), averaged along axis 0, ranked, slow part removed
    v = np.nanmean(np.minimum(np.abs(parts), 40), 0); v = rankdata(v); f = np.fft.rfft(v - v.mean()); f[:max(2, len(v) // 40)] = 0; return np.fft.irfft(f, len(v))
def fit(v, first, grid=np.arange(.2235, .2295, 5e-6)):
    t = np.arange(len(v)) + first; z = np.exp(-2j * np.pi * np.outer(grid, t)) @ v; i = np.abs(z).argmax(); return grid[i], z[i], np.abs(z[i]) / np.sqrt((v ** 2).sum())
def phase(v, first, f): return np.exp(-2j * np.pi * f * (np.arange(len(v)) + first)) @ v
deg = lambda z: np.degrees(np.angle(z))
(B, kB), (L, kL), (N, kN) = public(); V = np.full((160, 1000), np.nan); V[kN] = N.max(2)[kN]; V[:50][kL] = L.max(2)[kL]; V[:30][kB] = B.max(2)[kB]
rng = np.random.default_rng(4)
def scatter(S, first, n=20, draws=200):   # S: steps, axis 0 averaged; blocks of axis 0 drawn again
    b = np.array_split(np.arange(len(S)), n); return np.array([(lambda r: (r[0], deg(r[1])))(fit(profile(S[np.concatenate([b[i] for i in rng.integers(0, n, n)])]), first)) for _ in range(draws)])
print("COLUMNS"); sv, sp = np.diff(V, axis=1), np.diff(Y[160:], axis=1); a, b = fit(profile(sv), 0), fit(profile(sp), 0); ea, eb = scatter(sv, 0)[:, 0].std(), scatter(sp, 0)[:, 0].std()
print("  videos, rows 0-159:      frequency %.5f +- %.5f, strength %.1f" % (a[0], ea, a[2])); print("  copy, rows 160-999:      frequency %.5f +- %.5f, strength %.1f" % (b[0], eb, b[2])); f = (a[0] / ea ** 2 + b[0] / eb ** 2) / (ea ** -2 + eb ** -2)
print("  difference %.5f = %.1f joint errors; phase at the common frequency %.0f and %.0f degrees" % (b[0] - a[0], abs(b[0] - a[0]) / np.hypot(ea, eb), deg(phase(profile(sv), 0, f)), deg(phase(profile(sp), 0, f))))
print("ROWS"); sv, sp = np.diff(V, axis=0).T, np.diff(Y[160:], axis=0).T; b = fit(profile(sp), 160); eb = scatter(sp, 160); p = deg(phase(profile(sp), 160, b[0])); q = phase(profile(sv), 0, b[0])
print("  copy, rows 160-999:      frequency %.5f +- %.5f, strength %.1f" % (b[0], eb[:, 0].std(), b[2])); print("  phase continued to the public rows %.0f, in the videos %.0f degrees, strength there %.1f" % (p, deg(q), abs(q) / np.sqrt((profile(sv) ** 2).sum())))
pub = np.array([deg(phase(profile(sv[np.concatenate([x[i] for i in rng.integers(0, 20, 20)])]), 0, b[0])) for x in [np.array_split(np.arange(1000), 20)] for _ in range(200)]); t = lambda d: (d + 180) % 360 - 180
print("  error of the phase in the videos %.0f degrees, of the continued one %.0f degrees" % (np.sqrt((t(pub - deg(q)) ** 2).mean()), np.sqrt((t(eb[:, 1] - p) ** 2).mean())))
