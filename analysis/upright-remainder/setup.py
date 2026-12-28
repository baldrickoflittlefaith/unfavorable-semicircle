"""Layers, candidates, wrong candidates and the lined-up frames. python -B setup.py RAR WORK > setup.txt ; RAR = folder with UPRIGHT.mp4 of the 2023 archive, WORK = empty scratch folder. Marks: CHECKS.txt."""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../mnat-round12")
from lib import *; from upright import FS, ix, first, D, d, W
from scipy.ndimage import binary_dilation as bd, correlate
rng = np.random.default_rng(26); say = lambda *a: print(*a, flush=True); GREY = np.array([.299, .587, .114])
# --- UPRIGHT lined up, the still fitted, the filter
e = D[:91].mean(0); out = {}; p = None
for c, f in FS.items():
    F = frames(f)[ix].astype("f4"); A, s = slides(F)
    if p is None: p, r = place(A, e); X = taps(e, p); h, c0 = ridge(X, A.ravel()); x = X @ h + c0; o = np.argsort(x); k = rising(x, A.ravel()); kx, ky = x[o], k(x[o])
    out[c + "_M"], out[c + "_s"], out[c + "_A"] = apply(F, s).astype("f4"), s, A
    H2 = [out[c + "_M"][q].mean(0) for q in (first, ~first)]; out[c + "_R"] = np.array([a - fit(a, X)[2] for a in H2]); Q = fit(A, X)[2]; out[c + "_Q"] = Q; say(c, "slides", np.round(s.std(0), 2), "explained by the still", round(share(A, Q), 3))
bar = edt(~np.tile(d > 100, (3, 3)))[100:200, 100:200]; keep = lay((bar < 4).astype(float), p) < .05; say("place", np.round(p, 4), "pixels away from the bars", keep.sum())
# --- layers from DELOCK's states (fit of held-pictures/blend.py, TIMES 3)
f = frames(one("*DELOCK*"), "rgb24"); n = np.arange(1, len(f)); dd = np.concatenate([np.abs(np.diff(f[i:i + 501].astype("i2"), axis=0)).mean((1, 2, 3)) for i in range(0, len(f) - 1, 500)])
b = np.r_[0, n[(dd >= 6) & (n % 3 == 2)], len(f)]; S = np.array([f[i:j].mean(0) for i, j in zip(b[:-1], b[1:])], "f4"); N = len(S); free = ~bd((S.min(3) > 110).any(0), np.ones((5, 5))); say("states", N, "first steps at frames", b[1:5], "free pixels", free.sum()); del f
v, w, px, py, G = 2.89, 2.90, 0., 6 * 2.90 / 8, 160; yy, xx = np.nonzero(free); FY, FX = np.mgrid[:100, :100]
cell = lambda y, x, dy, dx: ((np.floor((y - dy * v + py) / w).astype(int) + 60) % G) * G + (np.floor((x - dx * v + px) / w).astype(int) + 90) % G
path = [(max(i - 51, 0), min(i, 51)) for i in range(N)]; K = np.array([cell(yy, xx, *q) for q in path]); Y = S[:, yy, xx]; sl = Y.mean(0); cnt = np.bincount(K.ravel(), minlength=G * G); acc = lambda q: np.stack([np.bincount(K.ravel(), q[..., c].ravel(), G * G) for c in range(3)], 1)
for _ in range(30): Mv = (acc(Y * sl) + 100) / (acc(np.broadcast_to(sl * sl, Y.shape)) + 100); Mv[cnt == 0] = 1; m = Mv[K]; sl = (Y * m).sum(0) / ((m * m).sum(0) + 1e-6)
ok = cnt >= 5; L = Mv.copy(); L[~ok] = Mv[ok].mean(0); say("cells read", ok.sum(), "likeness of layers' product with the states", round(co((sl * m), Y), 3))
fill = np.zeros((100, 100, 3)); fill[yy, xx] = sl; g = lambda q: gaussian_filter(q, 2.5, mode="wrap"); wt = g(free.astype(float)); sm = np.stack([g(fill[..., c]) / np.maximum(wt, 1e-3) for c in range(3)], 2); still = np.where(free[..., None], fill, sm)
def window(l, q, t=0):                      # moving layer under DELOCK at displacement q; t = one of 8 ways up
    a = l[cell(FY, FX, *q)]; a = a.transpose(1, 0, 2) if t & 4 else a; a = a[::-1] if t & 1 else a; return a[:, ::-1] if t & 2 else a
known = lambda q: ok[cell(FY, FX, *q)].mean(); say("cells known under the window, lowest on the path", round(min(known(q) for q in path), 2))
# --- candidates through UPRIGHT's reduction and filter, away from the bars
ker = h.reshape(7, 7); low = lambda a: correlate(lay(a, p, n=56), ker)[3:53, 3:53][keep]
T0 = np.stack([np.ones(keep.sum()), low(e)], 1); clean = lambda a: a - (a @ T0) @ np.linalg.inv(T0.T @ T0) @ T0.T
def bank(l, qs, t=0): return np.array([[low(z @ GREY) for z in (u, u * still)] for u in (window(l, q, t) for q in qs)], "f4").transpose(1, 0, 2)          # form, displacement, pixel
def wrong(j):
    if j < 36: a, b_ = 3 + j // 6, 3 + j % 6; return L, [(-a, i) if i <= 51 else (i - 51, 51 + b_) for i in range(1, N)], 0
    if j < 43: return L, path[1:], j - 35
    l = L.reshape(G, G, 3).copy(); y, x = np.nonzero(ok.reshape(G, G))
    if j < 71: l[y, x] = l[y, x][rng.permutation(len(y))]; return l.reshape(-1, 3), path[1:], 0
    B = np.array([(q, r) for q in range(20, 100, 3) for r in range(30, 130, 3) if ok.reshape(G, G)[q:q + 3, r:r + 3].all()]); s_ = L.reshape(G, G, 3); o_ = rng.permutation(len(B))
    for (q, r), (q2, r2) in zip(B, B[o_]): l[q:q + 3, r:r + 3] = s_[q2:q2 + 3, r2:r2 + 3]
    return l.reshape(-1, 3), path[1:], 0
say("off the path: cells known, lowest", round(min(known(q) for j in range(36) for q in wrong(j)[1]), 2))
C = [bank(L, path[1:])] + [bank(*wrong(j)) for j in range(100)]; C = np.array(C); say("candidates", C.shape)
true = C[0]; say("neighbouring displacements alike (alone, multiplied)", [round(float(np.median([co(clean(z[i]), clean(z[i + 1])) for i in range(85)])), 2) for z in true], "; five steps apart", [round(float(np.median([co(clean(z[i]), clean(z[i + 5])) for i in range(80)])), 2) for z in true], "; the two forms at one displacement", round(float(np.median([co(clean(true[0, i]), clean(true[1, i])) for i in range(86)])), 2), "; share of a candidate not in the still's own pattern", [round(float(np.median([clean(z[i]).var() / z[i].var() for i in range(86)])), 2) for z in true])
np.savez(W + "/setup.npz", C=C, T0=T0, keep=keep, p=p, h=h, c0=c0, kx=kx, ky=ky, e=e, still=still, L=L, path=np.array(path), **out)
