"""Shared by upright.py and moments.py: frames, lining up, DELOCK as a tile, the fit. numpy, scipy, ffmpeg. RAR = folder with the MP4 copies taken out of the archive of 2023."""
import glob, os, subprocess, numpy as np
from scipy.ndimage import shift, map_coordinates, gaussian_filter, distance_transform_edt as edt
from scipy.optimize import minimize
P = os.path.dirname(os.path.abspath(__file__)).rsplit("/analysis/", 1)[0]
one = lambda g: sorted(glob.glob(f"{P}/one-offs/*/{g}"))[0]
co = lambda a, b: float(np.corrcoef(np.ravel(a), np.ravel(b))[0, 1])


def frames(f, pix="gray"):
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout
    w, h = [int(x) for x in q.strip().strip(",").split(",")[:2]]; c = 1 if pix == "gray" else 3
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", pix, "-f", "rawvideo", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
    a = np.frombuffer(b, np.uint8); return a.reshape((-1, h, w) + ((3,) if c == 3 else ()))


def slides(F, st=.25, reach=3.5, rounds=5):
    "lines frames up with their own average; returns the average and the slides"
    r = np.arange(-int(reach / st), int(reach / st) + 1) * st; c = (slice(4, -4),) * 2; A = F.mean(0); G = [(y, x) for y in r for x in r]
    B = np.zeros((len(G), len(F), (F.shape[1] - 8) ** 2), "f4")
    for k, s in enumerate(G):
        b = shift(F, (0,) + s, order=1, mode="nearest")[:, 4:-4, 4:-4].reshape(len(F), -1); b = b - b.mean(1)[:, None]; B[k] = b / np.maximum(np.linalg.norm(b, axis=1), 1e-9)[:, None]
    for _ in range(rounds):
        t = A[c].ravel(); t = (t - t.mean()).astype("f4"); k = (B @ t).argmax(0); s = np.array([G[i] for i in k]); A = apply(F, s).mean(0)
    return A, s


apply = lambda F, s: np.array([shift(f, q, order=1, mode="nearest") for f, q in zip(F, s)])


def lay(a, p, n=50, over=4):
    "picture a (100 x 100, repeating) under n x n pixels: p = size down, size across, turn in degrees, row, column"
    sy, sx, t, r, c = p; g = (np.arange(n * over) + .5) / over - n / 2; Y, X = np.meshgrid(g, g, indexing="ij"); t = np.deg2rad(t)
    y = (Y * np.cos(t) + X * np.sin(t)) / sy + r; x = (-Y * np.sin(t) + X * np.cos(t)) / sx + c
    v = map_coordinates(a, [y - .5, x - .5], order=1, mode="grid-wrap"); return v.reshape(n, over, n, over).mean((1, 3))


def place(A, a):
    "best size, turn and place of a under A (r, c = the point of a under the middle of A)"
    best = (-9,)
    for s in (.385, .39, .395):
        for r in np.arange(0, 100, 2.):
            for c in np.arange(0, 100, 2.): best = max(best, (co(lay(a, (s, s, 0, r, c), over=2), A), s, r, c))
    _, s, r, c = best; f = lambda p: -co(lay(a, (p[0] / 100, p[1] / 100, p[2], p[3], p[4])), A)
    m = minimize(f, [s * 100, s * 100, 0, r, c], method="Nelder-Mead", options=dict(initial_simplex=np.array([[s * 100, s * 100, 0, r, c]] + [[s * 100 + d[0], s * 100 + d[1], d[2], r + d[3], c + d[4]] for d in np.diag([1, 1, 1, 1.5, 1.5])]), maxiter=900, xatol=1e-3, fatol=1e-6))
    p = m.x.copy(); p[:2] /= 100; return tuple(p), -m.fun


def taps(a, p, k=3):
    "a laid under UPRIGHT with every slide of up to k pixels: columns for a free filter"
    sy, sx, t, r, c = p; big = lay(a, p, n=50 + 2 * k, over=4); return np.stack([big[k + i:k + i + 50, k + j:k + j + 50].ravel() for i in range(-k, k + 1) for j in range(-k, k + 1)], 1)


yy, xx = np.mgrid[:50, :50]; GROUP = ((yy % 39) // 5 * 3 + (xx % 39) // 5 * 5) % 8      # a pixel and the one 39 away are always in the same group


def ridge(X, y, lam=30.):
    m = X.mean(0); Z = X - m; h = np.linalg.solve(Z.T @ Z + lam * len(y) * np.eye(X.shape[1]), Z.T @ (y - y.mean())); return h, y.mean() - m @ h


def rising(x, y):
    "free rising curve, by pooling neighbours; returned as a function"
    o = np.argsort(x); xs, v = x[o], [[b, 1] for b in y[o]]; out = []
    for b, n in v:
        out.append([b, n])
        while len(out) > 1 and out[-2][0] >= out[-1][0]: b1, n1 = out.pop(); b0, n0 = out.pop(); out.append([(b0 * n0 + b1 * n1) / (n0 + n1), n0 + n1])
    f = np.repeat([b for b, n in out], [n for b, n in out]); return lambda q: np.interp(q, xs, f)


def fit(A, X):
    "prediction of A for every pixel from groups that do not hold it: plain, with filter, with filter and curve"
    y = A.ravel(); g = GROUP.ravel(); mid = X.shape[1] // 2; o = np.zeros((3, 2500))
    for k in range(8):
        t, u = g != k, g == k; b = np.polyfit(X[t, mid], y[t], 1); o[0, u] = np.polyval(b, X[u, mid]); h, c = ridge(X[t], y[t]); o[1, u] = X[u] @ h + c; o[2, u] = rising(X[t] @ h + c, y[t])(o[1, u])
    return o.reshape(3, 50, 50)


share = lambda A, Q: 1 - ((A - Q) ** 2).sum() / ((A - A.mean()) ** 2).sum()


def itself(R, lo=10, hi=42):
    "likeness with itself moved down and across"
    d = {k: co(R[k:], R[:-k]) for k in range(lo, hi + 1)}; a = {k: co(R[:, k:], R[:, :-k]) for k in range(lo, hi + 1)}; return d, a


def slid(R, S, m=20):
    "likeness of R and S in place, and the best when slid by 4 to m pixels"
    v = [co(R[max(0, i):50 + min(0, i), max(0, j):50 + min(0, j)], S[max(0, -i):50 + min(0, -i), max(0, -j):50 + min(0, -j)]) for i in range(-m, m + 1) for j in range(-m, m + 1) if max(abs(i), abs(j)) >= 4]; return co(R, S), max(v)
