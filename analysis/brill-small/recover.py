"""Parts 4a to 4d and the pictures.  python3 -B analysis/brill-small/recover.py"""
import sys; sys.path.insert(0, "analysis/brill-small")
import importlib.util as u
s = u.spec_from_file_location("c1", "analysis/brill-small/codecs.py"); c1 = u.module_from_spec(s); s.loader.exec_module(c1)
from model import *; from lib import posted, luma, public; from scipy.linalg import solveh_banded
P = posted(); Y = luma(P); M = P.max(2); sat = M - P.min(2)
(B, kB), (L, kL), (N, kN) = public(); X = N.copy(); k = kN.copy(); X[:50][kL] = L[kL]; k[:50] |= kL; X[:30][kB] = B[kB]; k[:30] |= kB; Vm = X.max(2); Vs = Vm - X.min(2)
def ph(v, f, x0=1): v = clean(v)[0]; z = (v * np.exp(-2j * np.pi * f * (np.arange(len(v)) + x0))).sum(); return abs(z), np.degrees(np.angle(z))
turn = lambda a, b: abs((a - b + 180) % 360 - 180)
print("4a LINES AND STEPS")
for name, m, s, kk, w in (("copy, columns", M, sat, None, 907), ("copy, rows", M.T, sat.T, None, 905), ("videos, columns", Vm, Vs, k, 907)):
    kk = np.ones(m.shape, bool) if kk is None else kk; T = 12; d = np.abs(np.diff(m, axis=1)) > T; ok = kk[:, 1:] & kk[:, :-1]
    line = (s[:, 1:-1] > 60) & (s[:, :-2] < 25) & (s[:, 2:] < 25) & kk[:, :-2] & kk[:, 1:-1] & kk[:, 2:]; l, r = d[:, :-1][line].mean(), d[:, 1:][line].mean()
    near = np.zeros(m.shape, bool); hot = s > 60
    for q in (-2, -1, 0, 1, 2): near |= np.roll(hot, q, 1)
    touch = np.zeros(d.shape, bool); touch[:, :-1] |= line; touch[:, 1:] |= line; far = ~(near[:, 1:] | near[:, :-1])
    share = lambda sel: (d & sel & ok).sum(0) / np.maximum((sel & ok).sum(0), 1); f = w / 4000
    cnt = (d & touch & ok).sum(0).astype(float); lc = line.sum(0).astype(float); a, b, c = ph(cnt, f), ph(share(far), f), ph(lc, f / 4, 2.5 - .5)
    lb = -c[1] * 16 / 360; print("  %-16s lines %6d  step on the left %.3f, on the right %.3f | steps touching lines: strength %.1f, place %.2f of 4 | steps away from lines: %.1f, place %.2f of 4 | apart %3.0f degrees | lines' own place %.2f of 16, apart from the far steps %3.0f" % (name, line.sum(), l, r, a[0], -a[1] / 90 % 4, b[0], -b[1] / 90 % 4, turn(a[1], b[1]), lb % 16, turn(-lb * 90, b[1])))
print("4b CELLS")
tr = np.r_[0:160, 160:300, 440:580, 720:860]; te = np.r_[300:440, 580:720, 860:1000]
def cells(A, p, o): i = np.floor((np.arange(1000) + .5 - o) / p).astype(int); return i - i.min()
def err(A, i, kk=None):   # flat along axis 1 only: the mean of each run of a row (a cell in one direction)
    n = i.max() + 1; c = np.bincount(i, minlength=n); C = np.concatenate([np.zeros((len(A), 1)), np.cumsum(A, 1)], 1); e = np.concatenate([[0], np.cumsum(c)]); m = (C[:, e[1:]] - C[:, e[:-1]]) / c; return ((A - m[:, i]) ** 2).mean()
def scan(A, a, b, extra=None):
    ps = np.arange(4.20, 4.6201, .005); R = []
    for p in ps:
        os = np.arange(0, p, .25); e = [err(A[a], cells(A, p, o)) for o in os]; o = os[int(np.argmin(e))]; R.append((err(A[b], cells(A, p, o)), o))
    v = np.array([r[0] for r in R]); fitl = np.polyval(np.polyfit(ps, v, 1), ps); d = (fitl - v) / v; i = int(d.argmax()); return ps[i], d[i], np.sort(np.delete(d, range(max(0, i - 4), i + 5)))[-1], R[i][1]
c1.rng = np.random.default_rng(3); x = c1.picture(); a = np.asarray(Image.fromarray(x).resize((227, 226), Image.BOX)); s1 = c1.finish(a, "bilinear")[0]; vp = [c1.finish(c1.CODECS["VP8 video"][0](x, q), "bilinear")[0] for q in (32, 40)]
for n, A in (("BRILL, columns", Y), ("BRILL, rows", Y.T), ("S1 227 enlarged, columns", s1), ("VP8 q32, 907", vp[0]), ("VP8 q40, 907", vp[1])): print("  %-26s deepest dip at %.3f: %.2f%% below the line; deepest elsewhere %.2f%%; offset %.2f" % ((n,) + tuple(np.array(scan(A, tr, te)) * (1, 100, 100, 1))))
print("4c SOLVING THE ENLARGEMENT (columns; mean squared error against the picture it is solved from, in per cent of its variance)")
def weights(n, m="bilinear"): return np.asarray(Image.fromarray(np.eye(n, dtype=np.float32)).resize((1000, n), METHODS[m])).T.astype(float)
def solve(A, n, m="bilinear", lam=1e-3): W = weights(n, m); return np.linalg.solve(W.T @ W + lam * np.eye(n), W.T @ A.T).T, W
def dip(A, m, target=None, kk=None):
    ns = np.arange(880, 936); e = []
    for n in ns:
        z, W = solve(A, n, m); r = z @ W.T; e.append(((r - A) ** 2).mean() / A.var() if target is None else ((r[:160] - target)[kk] ** 2).mean() / target[kk].var())
    e = np.array(e); d = np.full(len(ns), np.nan); d[1:-1] = ((e[:-2] + e[2:]) / 2 - e[1:-1]) / e[1:-1]; i = int(np.nanargmax(d)); return ns[i], d[i], 1 + int((d > d[27]).sum()), e[27]
Vg = luma(X)
for n, A, t, kk in (("BRILL against the videos", Y, Vg, k), ("BRILL against itself", Y, None, None), ("VP8 q32 of 907", vp[0], None, None), ("VP8 q40 of 907", vp[1], None, None)):
    for m in ("bilinear", "bicubic"): r = dip(A, m, t, kk); print("  %-26s %-8s deepest dip at %d (%.2f%%), 907 has rank %d of 54, error %.4f" % (n, m, r[0], 100 * r[1], r[2], r[3]))
print("   other sizes, BRILL against the videos:", " ".join("%d:%.3f" % (n, ((solve(Y, n)[0] @ weights(n).T)[:160] - Vg)[k].__pow__(2).mean() / Vg[k].var()) for n in (453, 500, 600, 700, 800, 907, 950)))
