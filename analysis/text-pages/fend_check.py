"""fend_check.py: how FEND's pictures are laid out in time.   nice python3 -B analysis/text-pages/fend_check.py > analysis/text-pages/fend_check.txt
Input: viewer/composites/series/fend-0.rgb to fend-19.rgb, one average colour for each saved frame. From the project folder; numpy only. Frames are counted from 1."""
import numpy as np
F = [np.fromfile("viewer/composites/series/fend-%d.rgb" % i, np.uint8).reshape(-1, 3).astype(float) for i in range(20)]; print("saved frames in each video:", {len(f) for f in F})
x = np.concatenate([f[:50000] for f in F]); print("without the last 2 of each:", len(x)); d = np.abs(np.diff(x, axis=0)).max(1)
print("\n1. WHEN DOES THE COLOUR CHANGE? Changes over 6 levels between neighbouring frames, by the place of the change in a rhythm of three")
for a, b in ((0, 88212), (88212, 300000), (300000, 600000), (600000, 999999)):
    i = np.flatnonzero(d[a:b] > 6) + a + 1; print("   frames %d to %d: %s" % (a + 1, b, np.bincount(i % 3, minlength=3).tolist()))
print("   changes over 60 levels in the first 88,212 frames (ends of rows):", np.bincount((np.flatnonzero(d[:88212] > 60) + 1) % 3, minlength=3).tolist())
g = np.arange(len(x)); p = (g + 1) // 3; P = np.stack([np.bincount(p, x[:, c]) for c in range(3)], 1) / np.bincount(p)[:, None]; print("   colours of three frames each:", len(P), "(the first has two frames)")
print("\n2. THE THREE CHARTS, one after another? Corners (top left, top right, bottom left, bottom right) as red, green, blue")
r, c = np.mgrid[0:99, 0:99]; A = np.stack([np.ones(9801), r.ravel(), c.ravel()], 1)
for s in range(3):
    C = P[1 + s * 9801:1 + (s + 1) * 9801].reshape(99, 99, 3); a = (1 + s * 9801) * 3; print("   chart %d: frames %d to %d (%s)" % (s + 1, a, a + 29402, [C[i, j].round().astype(int).tolist() for i, j in ((0, 0), (0, 98), (98, 0), (98, 98))]), "| likeness of a row with the next %.3f" % np.corrcoef(C[1:].ravel(), C[:-1].ravel())[0, 1])
print("   the key ends with frame %d of the series, frame %d of FEND 1, at %.1f s of it" % (88211, 38211, 38211 / 30))
Q = P[29404:]; print("\n3. THE REST: %d colours, %.1f%% of the series; red %.0f to %.0f, green %.0f to %.0f, blue %.0f to %.0f" % (len(Q), 100 * len(Q) / len(P), *[f(Q[:, c]) for c in range(3) for f in (np.min, np.max)]))
print("   straight line between posting time and each colour (likeness):", np.corrcoef(np.arange(len(Q)), Q.T)[0, 1:].round(3).tolist())
o = np.array([127.69, 127.44, 98.19]); u = (Q - o) / 284 + .5; b = (u >= .5) @ [4, 2, 1]; t = np.arange(len(Q))
print("   the eight boxes of the cube (centre 127.7, 127.4, 98.2, side 284), in the order red, green, blue, low before high:")
for k in range(8):
    w = t[b == k]
    if len(w): lo, hi = np.percentile(w, [1, 99]); print("     red %s, green %s, blue %s: %6d colours, 98%% of them between colour %d and %d of the rest; share of that stretch %.3f" % (*("high" if k >> j & 1 else "low" for j in (2, 1, 0)), len(w), lo, hi, (b[int(lo):int(hi) + 1] == k).mean()))
C = P[1 + 2 * 9801:1 + 3 * 9801]; k = np.zeros((256, 256)); s = np.zeros((256, 256)); X, Y = Q[:, 0].round().astype(int), Q[:, 1].round().astype(int); np.add.at(k, (Y, X), 1); np.add.at(s, (Y, X), Q[:, 2])
# where a cell of chart 3 lies: across from 2 to 253, down from 1 to 253 (the corners printed above); average of the rest within 1 level of that place
xs, ys = np.linspace(2, 253, 99).round().astype(int), np.linspace(1, 253, 99).round().astype(int); M = np.full((99, 99), np.nan)
for i, y in enumerate(ys):
    for j, x0 in enumerate(xs): z = k[max(0, y - 1):y + 2, max(0, x0 - 1):x0 + 2]; M[i, j] = s[max(0, y - 1):y + 2, max(0, x0 - 1):x0 + 2].sum() / z.sum() if z.sum() else np.nan
b3 = C[:, 2].reshape(99, 99); o = ~np.isnan(M); r = np.random.default_rng(0)
print("\n4. THE SAME SHAPE? Blue of chart 3 against the average blue of the rest at the same place: likeness %.3f over %d of 9,801 places; shuffled, best of 200 %.3f" % (np.corrcoef(b3[o], M[o])[0, 1], o.sum(), max(np.corrcoef(b3[o], r.permutation(M[o]))[0, 1] for _ in range(200))))
print("   places of the 256 x 256 field with at least one colour: %.1f%%; colours in each such place, on average %.1f" % (100 * (k > 0).mean(), k[k > 0].mean()))
