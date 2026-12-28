"""Does the picture go on across the cut in every part?  Added after cut.png was looked at, in which several lines stop at the cut.  In the project folder:
OMP_NUM_THREADS=1 nice -n 15 python3 -B analysis/brother-layers/seam.py > analysis/brother-layers/seam.txt"""
import sys, numpy as np
sys.path[:0] = ["analysis/brother-layers"]
from lean import picture, prepare
g = picture().mean(2); A = prepare(g); m = np.arange(12); y = np.arange(512); ST = np.arange(-20, 21)
def two(a, sg): a = a if sg > 0 else a[:, ::-1]; return a[(y[:, None] - m) % 512, m].mean(1), a[(y[:, None] + m) % 512, 511 - m].mean(1)
print("Likeness of the 12 pixels on either side along '/' lines, by blocks of 64 rows: at the cut, step 1 | best step of -20 to 20 | the same at step 1 for the 31 cuts inside (every 16 columns): middle, share lower than the cut")
R = {k: two(np.roll(A, -k, 1), 1) for k in range(0, 512, 16)}
for t in range(0, 512, 64):
    s = slice(t, t + 64); f = lambda k, d: np.corrcoef(R[k][0][s], np.roll(R[k][1], -d)[s])[0, 1]; z = np.array([f(0, d) for d in ST]); i = np.array([f(k, 1) for k in range(16, 512, 16)]); print(f"  rows {t:3}-{t + 63:3}: {f(0, 1):+.2f} | {ST[z.argmax()]:+d} ({z.max():.2f}) | {np.nanmedian(i):+.2f}, {np.nanmean(i < f(0, 1)):.2f}")
print("Mean step in brightness between neighbouring columns c and c + 1 of the same row (log scale), and its place among all 512 pairs"); G = np.log1p(g); d = np.abs(G - np.roll(G, -1, 1))
for n, s in (("all rows", slice(None)), ("rows 0-255", slice(0, 256)), ("rows 256-511", slice(256, 512)), ("rows 230-299", slice(230, 300))): q = d[s].mean(0) / np.maximum(G[s].mean(0) + np.roll(G[s].mean(0), -1), .05); print(f"  {n}: at the cut {q[511]:.3f}, middle of the others {np.median(q[:511]):.3f}, share of the others that are smaller {(q[:511] < q[511]).mean():.2f}")
print("Lit lines ('/', at least 7 of 12 pixels) that reach the cut from the right end of the picture, and are lit on at least 4 of 12 beyond it; the same at the inside cuts")
L = g > 10; r = {}
for k in range(0, 512, 16): u, v = two(np.roll(L, -k, 1).astype(float), 1); v = np.roll(v, -1); a = v >= 7 / 12; b = u >= 7 / 12; r[k] = (a.sum(), (a & (u >= 1 / 3)).sum(), b.sum(), (b & (v >= 1 / 3)).sum())
print("  at the cut: %d lines on the left of it, %d go on; %d on the right of it, %d go on" % r[0]); s = np.array([r[k] for k in r if k]).sum(0); print("  inside cuts together: share that go on %.2f and %.2f" % (s[1] / s[0], s[3] / s[2]))
print("Lines that go on at the cut, by row step (0: layer 511 wide; 1: tiled square picture). A layer 511 wide has no break at this cut, so about 0.7 of its lines would go on at step 0")
u, v = two(L.astype(float), 1)
for d in range(-3, 6): w = np.roll(v, -d); a, b = w >= 7 / 12, u >= 7 / 12; print(f"  step {d:+d}: from the left {int((a & (u >= 1 / 3)).sum())} of {a.sum()}, from the right {int((b & (w >= 1 / 3)).sum())} of {b.sum()}")
print("The same at step 1 by blocks of 32 rows (row on the right side): lines on either side, going on"); w = np.roll(v, -1); a, b = w >= 7 / 12, u >= 7 / 12
for t in range(0, 512, 32): s = slice(t, t + 32); print(f"  rows {t}-{t + 31}: {int((a | b)[s].sum())}, {int(((a & (u >= 1 / 3)) | (b & (w >= 1 / 3)))[s].sum())}", end=";")
print()
