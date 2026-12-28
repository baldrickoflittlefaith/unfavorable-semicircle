"""GOLDEN forged from the public video: ink in the three text rows, and colours tidied.  python3 -I golden2.py OUTDIR"""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[2])
import sys, numpy as np
from PIL import Image
R = PROJECT + "/"; G = np.asarray(Image.open(R + "sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(float); C = np.fromfile(R + "viewer/composites/one-offs/golden.rgb", np.uint8).reshape(769, 769, 3).astype(float); rng = np.random.default_rng(1); cor = lambda a, b: np.corrcoef(a, b)[0, 1]
A, B = G[364:367, 387:], C[364:367, 387:]; mark = B.mean(2) > 15; near = C[[363, 367], 387:].reshape(-1, 3); near = near[(near[:, 1] > near[:, 0] + 15) & (near[:, 2] < 15)]; print("green pixels in the video in the rows just above and below:", len(near), "middle", np.median(near, 0))
F = C.copy(); f = F[364:367, 387:]; f[~mark] = near[rng.integers(0, len(near), (~mark).sum())]; ink = (A[..., 1] > A[..., 0] + 15) & (A[..., 2] < 15)
print("ink in the right place: ours %d, account %d, both %d" % ((~mark).sum(), ink.sum(), (ink & ~mark).sum())); q = ink & ~mark; print("shade of the ink, ours against the account: fit %.3f, within 8 levels %.3f; spread ours %.1f, account %.1f" % (cor(f[q][:, 1], A[q][:, 1]), (np.abs(f[q] - A[q]).max(1) <= 8).mean(), f[q][:, 1].std(), A[q][:, 1].std()))
v = np.where(ink, A[..., 1], np.nan); 
def lag(k): a, b = v[:, :-k], v[:, k:]; m = np.isfinite(a) & np.isfinite(b); return cor(a[m], b[m])
L = {k: lag(k) for k in range(5, 160)}; o = sorted(L, key=L.get, reverse=True)[:4]; print("does the account's ink repeat? best distances", [(k, round(L[k], 3)) for k in o], " middle of all", round(np.median(list(L.values())), 3))
m = mark.astype(float).sum(0); M = {k: cor(m[:-k], m[k:]) for k in range(5, 160)}; o = sorted(M, key=M.get, reverse=True)[:4]; print("do the video's own marks repeat?", [(k, round(M[k], 3)) for k in o])
fold = lambda w: np.array([np.nanmean(w[:, i::51]) for i in range(51)]); print("video's marks per column of the 51 against the account's ink there: fit %.3f" % cor(fold(mark.astype(float)), fold(v)))
rest = np.ones((769, 769), bool); rest[364:367] = 0; lit = rest & (C.mean(2) > 40); lev = np.array([0, 64, 128, 192, 255.]); T = lev[np.abs(C[..., None] - lev).argmin(-1)]; T = np.where((np.abs(T - C).max(2) <= 9)[..., None], T, C)
for n, X in (("video as it is", C), ("tidied to 0, 64, 128, 192, 255", T)): print(f"  {n}: exactly the account's colour, lit pixels outside the text {(np.abs(X - G).max(2)[lit] == 0).mean():.3f}, within 2 {(np.abs(X - G).max(2)[lit] <= 2).mean():.3f}")
sub = lit & (G.min(2) >= 6) & (G.max(2) <= 249) & (np.abs(T - C).max(2) > 0); print("  lit pixels with in-between colours the tidying can't help:", int(sub.sum()), " different colours: account", len(np.unique(G[sub], axis=0)), " video", len(np.unique(C[sub], axis=0)))
F[rest] = T[rest]; np.save(sys.argv[1] + "/goldenfake.npy", F.astype(np.uint8))
