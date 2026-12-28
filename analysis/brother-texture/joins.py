"""Where are the 16 colours too many (262,160 for 262,144)? Do neighbouring videos share a colour at the join, and what row length holds inside a video?   python -B -I joins.py > joins.txt"""
import re, sys; from pathlib import Path; import numpy as np
P = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(P / "analysis/pictures-study"))
from pic import load; from unrate import fit, source_index
F = sorted((f for f in (P / "viewer/composites/series").glob("brother-*.rgb") if f.stem != "brother-2b"), key=lambda f: int(re.search(r"\d+", f.stem)[0])); V = []
for f in F: x = load([f]); w, ph, _ = fit(x, 23); s = source_index(len(x), 23, ph); s -= s[0]; m = np.bincount(s); V.append(np.stack([np.bincount(s, x[:, c]) / m for c in range(3)], 1))
print("last three colours of a video | first three of the next (brightness)")
for a, b in zip(V, V[1:]): print(a[-3:].mean(1).round().astype(int), b[:3].mean(1).round().astype(int))
g = [np.log1p(v.sum(1)) for v in V]
def tot(d):
    "likeness of rows on both sides of every join when d colours are dropped there (or added, d < 0): 4 rows up and down"
    o = []
    for a, b in zip(g, g[1:]):
        u = a[-512:]; k = np.arange(512) + d; ok = (k >= 0) & (k < len(b)); o.append((u[ok], b[k[ok]]))
    return np.corrcoef(np.concatenate([p[0] for p in o]), np.concatenate([p[1] for p in o]))[0, 1]
print("drop at joins, likeness of the row before with the row after:", {d: round(float(tot(d)), 3) for d in range(-4, 5)})
print("inside videos, likeness at distance 512+s:", {s: round(float(np.mean([np.corrcoef(v[:-512 - s], v[512 + s:])[0, 1] for v in g])), 3) for s in range(-4, 5)})
print("the same at distance 4 x 512 + s:", {s: round(float(np.mean([np.corrcoef(v[:-2048 - s], v[2048 + s:])[0, 1] for v in g])), 3) for s in range(-8, 9)})
x = np.concatenate(g); n = len(x); print("last row against first row, by total length used:", {L: round(float(np.corrcoef(x[L - 512:L], x[:512])[0, 1]), 3) for L in range(262138, 262161)})
print("the last row against the first at every slide, five best:", (lambda c: [(int(i), round(float(c[i]), 3)) for i in np.argsort(-c)[:5]])(np.array([np.corrcoef(x[262144 - 512:262144], np.roll(x[:512], k))[0, 1] for k in range(512)])))
print("\nBEST SLIDE between rows k apart (inside videos, rows of 512), high-passed brightness: k, best slide, likeness, next best slides")
from numpy.fft import rfft, irfft
A = {}
for k in (1, 2, 3, 4, 6, 8, 12, 14):
    c = np.zeros(161)
    for v in g:
        w = np.minimum(v, np.quantile(v, .97)); w = w - np.convolve(w, np.ones(41) / 41, "same")
        for j, s in enumerate(range(-80, 81)):
            d = 512 * k + s
            if d < len(w): c[j] += np.corrcoef(w[:-d], w[d:])[0, 1] / 32
    o = np.argsort(-c)[:5]; print(k, [(int(i) - 80, round(float(c[i]), 3)) for i in o], "spread of the other slides %.3f" % c.std())
