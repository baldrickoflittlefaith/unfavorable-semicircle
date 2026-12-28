"""Shared by films.py and real.py: the search and the measure. Marks: CHECKS.txt."""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../mnat-round12")
import lib; from lib import *
W = sys.argv[2]; z = np.load(W + "/setup.npz"); T0, keep, p, h, e = z["T0"], z["keep"], z["p"], z["h"], z["e"]; ix = np.r_[0:128:2, 170:362:2]; first = ix < 128
PR = (T0 @ np.linalg.inv(T0.T @ T0)); clean = lambda a: a - (a @ PR) @ T0.T
C = clean(z["C"]).astype("f4")                                                                          # set (0 = true), form, displacement, pixel
off = np.minimum(np.arange(86)[:, None] + ix[None] // 60, 85)                                              # running: displacement at each frame
def running(half): w = np.stack([np.bincount(off[i][half], minlength=86) for i in range(86)]) / half.sum(); return np.einsum("ij,sfjp->sfip", w.astype("f4"), C)
C1, C2 = np.stack([C, running(first)], 2), np.stack([C, running(~first)], 2); N1 = (C1 ** 2).sum(-1)         # set, form, way in time, displacement, pixel
mean1 = np.stack([np.arange(86.), off[:, first].mean(1)])


def search(r1, r2):
    "for every set the best candidate on r1 and its E on r2: E of all sets, (form, way, displacement) of the true one, its gain and share on the first half"
    r1, r2 = clean(r1).astype("f4"), clean(r2).astype("f4"); q = C1 @ r1; g = np.maximum(q / N1, 0); s = (g * q).reshape(len(C), -1); k = s.argmax(1); E = []
    for j, i in enumerate(k): u = np.unravel_index(i, q.shape[1:]); E.append(1 - ((r2 - g[(j,) + u] * C2[(j,) + u]) ** 2).sum() / (r2 ** 2).sum()); un = u if j == 0 else un
    return np.array(E), tuple(int(x) for x in un), float(g[(0,) + un]), float(s[0].max() / (r1 ** 2).sum())
def rests(M): A = [M[q].mean(0) for q in (first, ~first)]; return [(a - fit(a, X)[2])[keep] for a in A]
X = taps(e, p)
same = lambda a, b: abs(mean1[a[1], a[2]] - mean1[b[1], b[2]]) < 1.5


def slides(F, st=.25, reach=3.5, rounds=5):
    "lib.slides, the same numbers, faster: a slide by quarter pixels is a mean of four whole-pixel slides"
    F = np.asarray(F, "f4"); r = np.arange(-int(reach / st), int(reach / st) + 1) * st; G = [(y, x) for y in r for x in r]; A = F.mean(0); cut = lambda i, j: F[:, 4 - i:46 - i, 4 - j:46 - j]; B = np.empty((len(G), len(F), 42 * 42), "f4")
    for k, (y, x) in enumerate(G):
        i, j = int(np.floor(y)), int(np.floor(x)); a, b = y - i, x - j; t = sum(np.float32(w) * cut(i + u, j + v) for u, v, w in ((0, 0, (1 - a) * (1 - b)), (1, 0, a * (1 - b)), (0, 1, (1 - a) * b), (1, 1, a * b)) if w).reshape(len(F), -1); t = t - t.mean(1)[:, None]; B[k] = t / np.maximum(np.linalg.norm(t, axis=1), 1e-9)[:, None]
    for _ in range(rounds): t = A[4:46, 4:46].ravel(); t = (t - t.mean()).astype("f4"); s = np.array([G[i] for i in (B @ t).argmax(0)]); A = apply(F, s).mean(0)
    return A, s
