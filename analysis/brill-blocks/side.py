"""The added sound of the left side, S = L - R.   PY side.py WORK > side.txt ; side-pairs"""
from common import *; import layers as ly; from scipy.signal import resample_poly, sosfiltfilt; from collections import defaultdict
rows = [l.split() for l in open(H + "/map.tsv")][1:]; q = 4410; n = int(B * R); keep = np.load(W + "keep.npy")
D = np.array(A[:, 0], float) - np.array(A[:, 1], float); lev = lambda x: np.array([20 * np.log10(np.std(cut(x, P0 + k * B, n)) + 1e-6) for k in range(NB)])
l = lev(D); lR = lev(A[:, 1]); med = np.median(l); print(f"middle level of S {med:.1f} dB, of the right side {np.median(lR):.1f} dB (1 = full scale)")
h = [np.std(cut(D, P0 + k * B + e, int(.1 * R))) for k in range(NB) for e in np.arange(.02, .7, .1)]; h = 20 * np.log10(np.array(h) + 1e-6).reshape(NB, -1); quiet = h < -36; print(f"tenths of a second with S under -36 dB: {quiet.mean():.1%}")
b = quiet.all(1); r = []
for k in np.flatnonzero(b):
    if r and k == r[-1][1] + 1: r[-1][1] = int(k)
    else: r.append([int(k), int(k)])
print("whole blocks without S:", b.sum(), r)
x = sosfiltfilt(ly.so, resample_poly(D, 1, 10)); Y = ly.blk(x, 0); YB = ly.blk(x, 0, True); Y3 = ly.blk(x, 1 / 3); L = defaultdict(list)
for d in (1, -1):
    C = ly.lines(Y3 @ (Y if d > 0 else YB).T, d); print("control, a third of a block later:", "forwards" if d > 0 else "turned", f"highest mean of five {C.max():.3f}"); M = Y @ (Y if d > 0 else YB).T
    if d > 0:
        for o in (-1, 0, 1): i = np.arange(max(0, -o), NB - max(0, o)); M[i, i + o] = 0
    O = ly.lines(M, d); np.save(W + f"S{d}.npy", M.astype("f2")); i, j = np.nonzero(O > .5); g = defaultdict(list)
    for a, e in zip(i, j):
        if a < e: g[e - a if d > 0 else a + e].append((a, M[a, e]))
    for m, v in sorted(g.items(), key=lambda z: z[1][0][0]):
        s = []
        for a, z in v:
            if s and a - s[-1][1] <= 6: s[-1][1] = a; s[-1][2].append(z)
            else: s.append([a, a, [z]])
        for a, e, z in s: print("S", "forwards moved by" if d > 0 else "turned   sum", m, f": {a}-{e} and {(a + m if d > 0 else m - a)}-{(e + m if d > 0 else m - e)}, {len(z)} blocks, likeness {np.mean(z):.2f}")
np.save(W + "Slev.npy", l)
