"""Tests 9, 10, 11 of CHECKS.txt.   WORK=... nice PYTHON -B analysis/diagonal-mesh/after.py make | run"""
import os, sys, subprocess, numpy as np; sys.path[:0] = ["analysis/diagonal-mesh", "analysis/diagonal-shape"]; W = os.environ["WORK"]; np.set_printoptions(precision=2, suppress=True, linewidth=220)
if sys.argv[1] == "make":                                          # QX from the squares of QA: A, B, C and the fourth corner D = found again as the corner that QB and QC send
    A, B = np.load(f"{W}/made-QA.npy"), np.load(f"{W}/made-QB.npy")          # QA = corners 1 2 0 of a square, QB = corners 0 1 2; corner 3 is taken from the same list below
    import io, contextlib, runpy
    with contextlib.redirect_stdout(io.StringIO()): k = runpy.run_path("analysis/diagonal-mesh/known.py")
    F = k["F"]; assert np.allclose(F[:, [1, 2, 0]], A); r = np.random.default_rng(5); d = r.integers(0, 4, len(F)); T = np.stack([F[np.arange(len(F)), (d + j) % 4] for j in (1, 2, 3)], 1); m = r.integers(0, 3, len(F)); T = np.stack([T[np.arange(len(T)), (m + j) % 3] for j in range(3)], 1); k["save"]("QX", T); sys.exit()
from partners import run, pairs; from common import video, yuv, rgb, L
f = f"{W}/yuv-v-QX.npy"
if not os.path.exists(f): np.save(f, video("v-QX"))
sent = lambda n: np.rint(yuv(np.clip(np.load(f"{W}/made-{n}.npy")[:14700].reshape(-1, 3), 0, 255))).reshape(-1, 3, 3); got = lambda n: np.load(f"{W}/yuv-{n}.npy").reshape(-1, 3, 3)
print("9a. OUR LISTS BEFORE THE VIDEO, whole levels"); [run("OURS " + n, sent(n)) for n in ("QA", "QB", "QC", "QX", "T", "I")]
print("\n9b. AFTER THE VIDEO"); run("OURS QX", got("v-QX"))
print("\n9c. share of opposite partners whose third corners are equal too")
T4 = np.array([.6, 2.2, 2.2])
for n in ("v-T", "v-I", "v-QX", "diagonal"):
    X = got(n); _, g, i, l, ((x, y), _) = pairs(X); print("  ", n, round(float((np.abs(X[g[x], (i[x] + 2) % 3] - X[g[y], (i[y] + 2) % 3]) <= T4).all(1).mean()), 3), "of", len(x))
print("\n10. area vectors left over, as a part of the area; volume (levels cubed)")
def sums(T): T = T - T.reshape(-1, 3).mean(0); a = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]) / 2; return L(a.sum(0)) / L(a).sum(), np.einsum("ij,ij->i", T[:, 0], np.cross(T[:, 1], T[:, 2])).sum() / 6
for n in ("T", "I"): print("   OURS", n, "exact", sums(np.load(f"{W}/made-{n}.npy")), "whole levels", sums(rgb(sent(n))), "after the video", sums(rgb(got("v-" + n))))
print("   DIAGONAL", sums(rgb(got("diagonal"))))
print("\n11. lags over 60 with most opposite partners less same-way ones")
for n in ("v-T", "v-I", "diagonal"):
    X = got(n); _, g, i, l, ((x, y), (u, v)) = pairs(X); h = np.bincount(g[y] - g[x], minlength=14700) - np.bincount(g[v] - g[u], minlength=14700); o = np.argsort(-h[61:])[:8] + 61; k = [h[a:b].sum() for a, b in ((1, 2), (2, 17), (17, 61), (61, 250), (250, 1000), (1000, 4000), (4000, 14700))]; print("  ", n, [(int(z), int(h[z])) for z in o], "| net partners by lag 1, 2-16, 17-60, 61-249, 250-999, 1000-3999, 4000 on:", k)
