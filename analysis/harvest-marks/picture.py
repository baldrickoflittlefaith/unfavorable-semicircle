"""python picture.py : checks 4 and 4b. Can H be calculated from HARVEST's picture?"""
import sys, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
a = np.delete(np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3), np.arange(8, 750, 15), 1).astype(np.int16)
G = np.dstack([a, a.mean(2).astype(np.int16)]); rng = np.random.default_rng(4)
names, V = [], []
def add(nm, m):
    """m: k x 700 of 0 and 1; keeps those with 10 to 90% ones"""
    s = m.mean(1); ok = np.flatnonzero((s >= .1) & (s <= .9)); V.append(m[ok].astype(np.int8)); names.extend((nm, int(i)) for i in ok)
def views(nm, P):
    """P: lines x 700 x 4"""
    for c, cn in enumerate(("red", "green", "blue", "bright")):
        q = P[:, :, c]; add(f"{nm} {cn} over middle", q > np.median(q, 1, keepdims=True)); add(f"{nm} {cn} over 12", q > 12); add(f"{nm} {cn} over 128", q > 128)
        for b in (7, 6, 5, 4): add(f"{nm} {cn} bit {b + 1}", q >> b & 1)
        add(f"{nm} {cn} over left", q > np.roll(q, 1, 1) + 4); add(f"{nm} {cn} over next line", q > np.roll(q, -1, 0) + 4)
rowsP = G[1:699]; views("row", rowsP); views("column", G[1:699].transpose(1, 0, 2)[:, np.r_[0, np.arange(698), 697]])
for o in (0, 1): views(f"woven {o}", np.repeat(G[1:321, o::2], 2, 1))
B = G[1:699, :, 3]; Bc = B[np.r_[0, np.arange(698), 697]]
for nm, q in (("columns", B), ("rows", Bc.T)):
    for st, v in (("middle", np.median(q, 0)), ("mean", q.mean(0)), ("highest", q.max(0)), ("black", (q < 13).mean(0))): add(f"all {nm}, {st}", (v > np.median(v))[None])
V = np.concatenate(V); print(len(V), "sources of 700 marks; two ways round, 700 shifts, both meanings:", len(V) * 2800, "comparisons")
Z = V.astype(np.float32); Z -= Z.mean(1, keepdims=True); Z /= np.linalg.norm(Z, axis=1, keepdims=True); F = np.concatenate([np.fft.rfft(Z[i:i + 2000]).astype(np.complex64) for i in range(0, len(Z), 2000)])
del Z
def best(t, where=False):
    t = t - t.mean(); t = t / np.linalg.norm(t); r = (0,)
    for w, x in (("as it is", t), ("backwards", t[::-1])):
        f = np.conj(np.fft.rfft(x)).astype(np.complex64)
        for i in range(0, len(F), 4000):
            q = np.fft.irfft(F[i:i + 4000] * f, 700); k = np.abs(q).argmax(); m = float(q.flat[k])
            if abs(m) > abs(r[0]): r = (m, names[i + k // 700], int(k % 700), w)
    return r
t = best(H.astype(float)); print("H: best phi %.3f," % t[0], t[1:], "(line counted from 0; shift)")
for e in (5, 10, 15, 20, 30):
    p = np.roll(G[399, :, 1] >> 6 & 1, -37).astype(float); i = rng.permutation(700)[:7 * e]; p[i] = 1 - p[i]; print("planted: green bit 7 of row 400, shift 37, %2d%% turned over:" % e, best(p))
s = np.array([abs(best(shufB(H, rng).astype(float))[0]) for _ in range(200)]); print("200 shuffles B: middle %.3f, 95%% %.3f, highest %.3f; as high as H: %d" % (np.median(s), np.percentile(s, 95), s.max(), (s >= abs(t[0])).sum()))
def agree(x, y): return float(max((np.roll(x, k) == y).mean() for k in range(1, len(x))))
print("\nL against H:"); K = 2 * np.array([[(np.roll(x, k) == L).mean() for k in range(700)] for x in (H, H[::-1])]) - 1
print("  largest agreement either way: H backwards, colours swapped, no shift %.4f; all other shifts, ways and meanings at most %.3f" % ((L == 1 - H[::-1]).mean(), (np.sort(np.abs(K).ravel())[-2] + 1) / 2))
m = []
for _ in range(10000):
    b = shufB(H, rng) * 2. - 1; f = np.fft.rfft(b); g = np.fft.rfft(L * 2. - 1); m.append(max(np.abs(np.fft.irfft(f * np.conj(g), 700)).max(), np.abs(np.fft.irfft(f * g, 700)).max()) / 700)
print("  10,000 shuffles B, best of all shifts, ways, meanings: middle %.3f, highest %.3f" % ((np.median(m) + 1) / 2, (max(m) + 1) / 2))
print("\n4b (i): pairs of lines, agreement over the middle value of brightness (turned, mirrored ... : one flip of the second line; swapped: 1 minus the figure); best of the other shifts")
def pair(nm, x, y):
    x = (x > np.median(x)).astype(int); y = (y > np.median(y)).astype(int); print("  %-22s as it is %.3f (shifts: %.3f), backwards %.3f (shifts: %.3f)" % (nm, (x == y).mean(), agree(x, y), (x == y[::-1]).mean(), agree(x, y[::-1])))
B = G[:, :, 3]; pair("column 1, column 700", B[1:699, 0], B[1:699, 699])
for p, q in ((325, 326), (628, 629), (325, 628), (325, 629), (326, 628), (326, 629)): pair(f"row {p}, row {q}", B[p - 1], B[q - 1])
up = B[1:350].astype(float); lo = B[350:699][::-1].astype(float)
def cc(p, q): return float(np.corrcoef(p.ravel(), q.ravel())[0, 1])
for nm, q in (("upside down", lo), ("turned", lo[:, ::-1])): print("  rows 2-350 against 699-351, %s: likeness %.3f, other shifts %.3f to %.3f" % (nm, cc(up, q), min(z := [cc(up, np.roll(q, k, 1)) for k in range(20, 681, 20)]), max(z)))
print("  mirrored in itself: %.3f" % cc(B[1:699].astype(float), B[1:699, ::-1].astype(float)))
print("\n4b (ii): middle colour of rows 690 to 699, then L's lit marks"); [print("  ", r, np.median(a[r - 1], 0).astype(int)) for r in range(690, 700)]; print("   700", np.median(a[699][L > 0], 0).astype(int))
