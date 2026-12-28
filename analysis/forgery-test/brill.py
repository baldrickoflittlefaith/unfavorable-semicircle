"""BRILL: what the public videos show, a fair test with real truth, and the part below row 160.  python3 -I brill.py YUVDIR"""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[2])
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fill import *; from PIL import Image
R = PROJECT + "/"; S = sys.argv[1]; D = R + "sources/community-wiki/docs/"; C = R + "viewer/composites/"; rd = lambda p: np.fromfile(C + p, np.uint8).reshape(-1, 3).astype(float)
P = np.asarray(Image.open(D + "june_22_brill_composite.jpg").convert("RGB")).astype(float); q = np.asarray(Image.open(D + "BRILL_composite.full.png")); B = q[..., :3].astype(float); okB = q[..., 3] > 0; cor = lambda a, b: np.corrcoef(a.ravel(), b.ravel())[0, 1]
b = rd("one-offs/brill-49999-long.rgb"); i = np.floor(np.arange(len(b)) * 19 / 15 + 1 / 3 + 1e-6).astype(int); i, b = i[i < 50000], b[i < 50000]
L = np.zeros((50000, 3)); kL = np.zeros(50000, bool); L[i] = b; kL[i] = 1; L, kL = L.reshape(50, 1000, 3), kL.reshape(50, 1000)
print("BRINE: line each video up with the public BRILL picture (videos 0 to 2 only)"); br = [rd(f"brine/{v}.rgb") for v in range(16)]; best = []
for n in (9990, 9995, 9999, 10000, 10001, 10005, 10010):
    for k in np.arange(-4, 2.01, 1 / 6):
        e = []
        for v in range(3): j = np.floor(np.arange(len(br[v])) * n / 5407 + k).astype(int); m = (j >= 0) & (j < 10000); T = B[v * 10:v * 10 + 10].reshape(-1, 3); o = okB[v * 10:v * 10 + 10].ravel(); m[m] &= o[j[m]]; e.append(np.abs(br[v][m] - T[j[m]]).mean())
        best.append((np.mean(e), n, round(k, 3)))
best.sort(); print("  pixels per video, offset, mean difference:", [(n, k, round(e, 2)) for e, n, k in best[:4]]); _, n, k = best[0]
N = np.zeros((160000, 3)); kN = np.zeros(160000, bool)
for v in range(16): j = np.floor(np.arange(len(br[v])) * n / 5407 + k).astype(int); m = (j >= 0) & (j < 10000); N[v * 10000 + j[m]] = br[v][m]; kN[v * 10000 + j[m]] = 1
N, kN = N.reshape(160, 1000, 3), kN.reshape(160, 1000)
print("fit with the posted picture: BRILL %.4f, BRILL 49999 %.4f, BRINE %.4f" % (cor(P[:30][okB].mean(1), B[okB].mean(1)), cor(P[:50][kL].mean(1), L[kL].mean(1)), cor(P[:160][kN].mean(1), N[kN].mean(1))))
any_ = kN.copy(); any_[:50] |= kL; any_[:30] |= okB; print("pixels of the posted 1,000,000 that some public video shows:", any_.sum(), "; rows 0-29", (~any_[:30]).sum(), "missing, 30-49", (~any_[30:50]).sum(), ", 50-159", (~any_[50:]).sum(), ", 160-999: 840000")
print("\nFAIR TEST: pixels BRILL 49999 drops, filled from BRILL 49999 alone, scored with the BRILL videos (rows 0-29)")
F = fills(L, kL); m = ~kL; m[30:] = 0; m[:30] &= okB; T = np.zeros_like(L); T[:30] = B; cc = kL.copy(); cc[30:] = 0; cc[:30] &= okB
print("  for scale, the same pixel in both videos: mean difference %.1f" % np.abs(L[cc].mean(1) - T[cc].mean(1)).mean())
for name, x in F.items(): d = score(x, T, m); w = np.abs(x[m] - T[m]).max(1); print(f"  {name:16s} fit {d['fit']:.3f}  mean error {d['error']:.1f}  colour right within 8: {(w <= 8).mean():.3f}   within 20: {(w <= 20).mean():.3f}")
d = score(np.concatenate([P[:50]]), T, m); w = np.abs(P[:50][m] - T[m]).max(1); print(f"  account's JPEG   fit {d['fit']:.3f}  mean error {d['error']:.1f}  colour right within 8: {(w <= 8).mean():.3f}   within 20: {(w <= 20).mean():.3f}")
w = np.abs(P[:50][cc] - T[cc]).max(1); print(f"  (account's JPEG on pixels BRILL 49999 does show: within 8: {(w <= 8).mean():.3f}   within 20: {(w <= 20).mean():.3f})")
print("\nROWS 50-159, pixels in no public video: how well do the video's pixels around foretell the posted ones?  (blend of the shown pixels)")
top = N.copy(); top[:50][kL] = L[kL]; top[:30][okB] = B[okB]; g = top.mean(2); e = around(g, any_, 1); reg = np.zeros((160, 1000), bool); reg[50:] = 1; p = P[:160].mean(2)
print("  account, unseen: fit %.3f   account, shown: fit %.3f" % (cor(p[reg & ~any_], e[reg & ~any_]), cor(p[reg & any_], e[reg & any_])))
print("\nROW 160 and the grid"); G = P.mean(2); step = np.abs(np.diff(G, axis=0)).mean(1); print("  change from one row to the next at 159/160: %.1f; middle of all rows %.1f, range of rows 100-220 %.1f to %.1f" % (step[159], np.median(step), step[100:220].min(), step[100:220].max()))
def grid(X, axis, first=0):   # coloured lines: share of strongly coloured pixels on each row or column, folded at 17.65
    s = (X.max(2) - X.min(2)) > 60; v = s.mean(1 if axis == 0 else 0).astype(float); v = v - np.convolve(np.pad(v, 9, "edge"), np.ones(19) / 19, "valid"); t = np.arange(len(v)) + first; best = max((abs((v * np.exp(2j * np.pi * t / T)).sum()) / np.abs(v).sum(), T) for T in np.arange(15, 21, .01)); z = (v * np.exp(2j * np.pi * t / 17.647)).sum()
    r = np.random.default_rng(0); nul = [abs((r.permutation(v) * np.exp(2j * np.pi * t / 17.647)).sum()) / np.abs(v).sum() for _ in range(1000)]; return "best period %.2f; at 17.647 strength %.2f (shuffled, highest of 1000: %.2f), phase %.1f pixels" % (best[1], abs(z) / np.abs(v).sum(), max(nul), (np.angle(z) / 2 / np.pi * 17.647) % 17.647)
print("  columns, posted rows 0-159  :", grid(P[:160], 1)); print("  columns, posted rows 160-999:", grid(P[160:], 1)); Q = np.where(any_[..., None], top, 0); print("  columns, public videos alone:", grid(Q, 1)); print("  rows, posted 0-159  :", grid(P[:160], 0)); print("  rows, posted 160-999:", grid(P[160:], 0, 160)); print("  rows, public videos alone:", grid(Q, 0))
np.savez_compressed(S + "/brilltop.npz", top=top.astype(np.uint8), known=any_)
print("\nOUR EXTENSION below row 160: strips of the public top, moved sideways by whole grid steps"); full = fills(top, any_, (1,), trees=60)["D model draw 1"]; g_ = 300 / 17; big = np.zeros((1000, 1000, 3)); big[:160] = full; r = np.random.default_rng(1); y = 160
while y < 1000: a = int(round(g_ * 8)); src = full[12 + 0: 12 + a] if a + 12 <= 160 else full[:a]; o = int(round((y - 0) / g_)); y0 = int(round(o * g_)); dx = int(round(g_ * r.integers(5, 50))); t = np.roll(full[:a + 18], dx, 1); [big.__setitem__(yy, t[int(round((yy / g_ % 8) * g_)) % (a + 17)]) for yy in range(y, min(1000, y + a))]; y += a
st = np.abs(np.diff(big.mean(2), axis=0)).mean(1); print("  change at row 159/160: %.1f, middle %.1f" % (st[159], np.median(st))); print("  columns, rows 160-999:", grid(big[160:], 1)); print("  rows, rows 160-999:", grid(big[160:], 0, 160)); print("  brightness, top 160 / below: posted %.0f / %.0f, ours %.0f / %.0f" % (P[:160].mean(), P[160:].mean(), big[:160].mean(), big[160:].mean())); np.save(S + "/brillfake.npy", big.astype(np.uint8))
