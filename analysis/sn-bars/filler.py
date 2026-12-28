"""Are the filler numbers even random draws from 1 to 38?   Tests fixed before looking (per series):
 1 u2 (bar 2, always exact): even counts?                 2 bars 5-7, 15-18, 37-50: same counts as the smallest of m even draws?
 3 u2 against itself 1..200 readings later: any link?     4 u2 against bars 3, 5, 6, 7, 16, 18, 37, 50 of the same frame
 5 u2 pairs (this value, next value): even over 38 x 38?  6 BROTHER, BELT: u2 in one video against the same place in every other video
 7 even over 38 x 38 against the picture number u3?
z = how far from chance, in standard deviations (above about 4 would matter, given the number of tests)."""
import numpy as np
from window import P, RULE
def chi(o, e):
    e = np.asarray(e, float); k = e > 5; x = ((o[k] - e[k]) ** 2 / e[k]).sum(); d = k.sum() - 1; return (x - d) / (2 * d) ** .5
def pair(x, y):
    h = np.histogram2d(x, y, bins=(39, 39), range=((0, 39), (0, 39)))[0]; e = h.sum(1)[:, None] * h.sum(0) / h.sum(); k = e > 1
    d = ((h.sum(1) > 0).sum() - 1) * ((h.sum(0) > 0).sum() - 1); return (((h - e)[k] ** 2 / e[k]).sum() - d) / (2 * d) ** .5
for n, per in (("rate", 16384), ("belt", 5500), ("brother", 180)):
    a = np.fromfile(P + n + ".col", np.uint8).reshape(50, -1).astype(int); N = a.shape[1]; b = a[1]
    print(f"\n{n}: {N} readings\n 1 u2 even over 1..38: z {chi(np.bincount(b, minlength=39)[1:], np.full(38, N / 38)):.1f}, never 0: {(b > 0).all()}")
    r = []
    for k in (5, 6, 7, 15, 16, 17, 18, 37, 38, 40, 44, 50):
        m = len(RULE[k - 2]); s = (np.arange(38, -1, -1) / 38) ** m; r.append(f"bar {k} (of {m}) {chi(np.bincount(a[k - 1], minlength=39)[1:], N * (s[:-1] - s[1:])):.1f}")
    print(" 2 smallest of m even draws, z: " + ", ".join(r))
    c = b - b.mean(); v = (c * c).mean(); z = [(c[:-g] * c[g:]).mean() / v * (N - g) ** .5 for g in range(1, 201)]; print(f" 3 later readings: strongest of 200, |z| {np.abs(z).max():.1f} (chance about 3)")
    print(" 4 same frame, z: " + ", ".join(f"bar {k} {np.corrcoef(b, a[k - 1])[0, 1] * N ** .5:.1f}" for k in (3, 5, 6, 7, 16, 18, 37, 50)))
    print(f" 5 pairs in time, z: {pair(b[:-1], b[1:]):.1f}     7 against u3, z: {pair(b, a[2]):.1f}")
    if n != "rate":
        v = [b[i:i + per] for i in range(0, N - per + 1, per)]; z = [(np.corrcoef(v[i], v[j])[0, 1]) * per ** .5 for i in range(len(v)) for j in range(i)]; print(f" 6 between videos: {len(z)} pairs, strongest |z| {np.abs(z).max():.1f} (chance about {(2 * np.log(len(z))) ** .5:.1f}), identical places {max((v[i] == v[j]).mean() for i in range(len(v)) for j in range(i)):.3f} (chance 0.026)")
