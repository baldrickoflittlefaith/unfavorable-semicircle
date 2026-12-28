"""Shared: the estimators. Each takes a class map y (-1 = not seen) and the number of classes, and gives the chance of each class at every place, shape K x H x W."""
import numpy as np, numba as nb, torch
from scipy.fft import rfft2, irfft2, next_fast_len
from scipy.ndimage import gaussian_filter, uniform_filter
torch.set_num_threads(1); F = np.float32
def onehot(y, K): return np.stack([(y == k) for k in range(K)]).astype(F), (y >= 0).astype(F)
def mean(y, K): c = np.bincount(y[y >= 0], minlength=K) + .5; return (c / c.sum()).astype(F)
class Conv:
    "all classes and the mask, with any kernel, edges empty"
    def __init__(s, Y, M, r=32):
        s.h, s.w = M.shape; s.s = (next_fast_len(s.h + r, True), next_fast_len(s.w + r, True)); s.f = rfft2(np.concatenate([Y, M[None]]), s.s)
    def __call__(s, k):
        z = np.zeros(s.s, F); a, b = np.array(k.shape) // 2; z[:k.shape[0], :k.shape[1]] = k; z = np.roll(z, (-a, -b), (0, 1)); o = irfft2(s.f * rfft2(z), s.s)[:, :s.h, :s.w]; return np.maximum(o, 0).astype(F)
def kernel(a, b=None, deg=0, hole=False):
    "Gaussian a pixels along, b across, scaled so that its sum is the number of places it is worth"
    b = b or a; r = int(np.ceil(3 * max(a, b))); y, x = np.mgrid[-r:r + 1, -r:r + 1]; t = np.deg2rad(deg); u = x * np.cos(t) - y * np.sin(t); v = x * np.sin(t) + y * np.cos(t); k = np.exp(-u * u / 2 / a / a - v * v / 2 / b / b)
    if hole: k[r, r] = 0
    return (k * k.sum() / (k * k).sum()).astype(F)
def ratio(o, m, a): return (o[:-1] + a * m[:, None, None]) / (o[-1] + a)
# plain
def plain(y, K, width, a, cv=None):
    Y, M = onehot(y, K); cv = cv or Conv(Y, M); return ratio(cv(kernel(width)), mean(y, K), a)
# adapt
@nb.njit(fastmath=True)
def _aws(Y, M, m, hmax, lam, a):
    K, H, W = Y.shape; q = np.zeros((H, W, K), np.float32); N = np.zeros((H, W), np.float32); h = 1.; q2 = np.zeros_like(q); N2 = np.zeros_like(N); first = True; YY = np.zeros((H, W), np.int64) - 1
    for k in range(K):
        for i in range(H):
            for j in range(W):
                if Y[k, i, j] > 0: YY[i, j] = k
    lq = np.zeros_like(q); s = np.zeros(K)
    while True:
        R = int(h)
        for i in range(H):
            for j in range(W):
                s[:] = 0; n = 0.; n2 = 0.
                for di in range(-R, R + 1):
                    ii = i + di
                    if ii < 0 or ii >= H: continue
                    for dj in range(-R, R + 1):
                        jj = j + dj
                        if jj < 0 or jj >= W or YY[ii, jj] < 0: continue
                        d = (di * di + dj * dj) / (h * h)
                        if d >= 1: continue
                        w = 1 - d
                        if not first:
                            t = 0.
                            for k in range(K): t += q[i, j, k] * (lq[i, j, k] - lq[ii, jj, k])
                            t *= N[i, j] / lam
                            if t >= 1: continue
                            w *= min(1., 2 * (1 - t))
                        s[YY[ii, jj]] += w; n += w; n2 += w * w
                e = n / max(n2 / max(n, 1e-9), 1e-9) if n > 0 else 0.
                for k in range(K): q2[i, j, k] = ((s[k] / n * e if n > 0 else 0.) + a * m[k]) / (e + a)
                N2[i, j] = e
        q[:] = q2; N[:] = N2; lq[:] = np.log(q); first = False
        if h >= hmax: break
        h = min(h * 1.3, hmax)
    return q
def adapt(y, K, hmax, lam, a): Y, M = onehot(y, K); return _aws(Y, M, mean(y, K), hmax, lam, a).transpose(2, 0, 1)
# tv
def tv(y, K, lam, kind, start, steps=250, eps=.003):
    "start: chances to begin from. kind 1: slopes, 2: bends"
    Y, M = onehot(y, K); m = torch.tensor(mean(y, K))[:, None, None]; Y = torch.tensor(Y); z = torch.tensor(np.log(np.maximum(start, 1e-6)).astype(F)).requires_grad_(True); opt = torch.optim.Adam([z], lr=.08); sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps, .004)
    for _ in range(steps):
        q = torch.softmax(z, 0); q = (1 - eps) * q + eps * m; s = torch.sqrt(q)
        if kind == 1: dy, dx = s[:, 1:, :-1] - s[:, :-1, :-1], s[:, :-1, 1:] - s[:, :-1, :-1]; p = torch.sqrt((dy * dy + dx * dx).sum(0) + 1e-5).sum()
        else:
            c = s[:, 1:-1, 1:-1]; yy = s[:, 2:, 1:-1] - 2 * c + s[:, :-2, 1:-1]; xx = s[:, 1:-1, 2:] - 2 * c + s[:, 1:-1, :-2]; xy = (s[:, 2:, 2:] + s[:, :-2, :-2] - s[:, 2:, :-2] - s[:, :-2, 2:]) / 4; p = torch.sqrt((yy * yy + xx * xx + 2 * xy * xy).sum(0) + 1e-5).sum()
        L = -(Y * torch.log(q)).sum() + lam * p; opt.zero_grad(); L.backward(); opt.step(); sch.step()
    with torch.no_grad(): return ((1 - eps) * torch.softmax(z, 0) + eps * m).numpy()
# patch
def patch(y, K, pilot, npil, hs, a, R=12, half=3):
    "pilot: first smooth picture; npil: number of places each of its values is worth. Several strengths hs at once"
    Y, M = onehot(y, K); S = np.sqrt(pilot).astype(F); H, W = M.shape; m = mean(y, K); O = [np.concatenate([Y, M[None]]) for _ in hs]; O2 = [M.copy() for _ in hs]; A = np.concatenate([Y, M[None]])
    for dy in range(0, R + 1):
        for dx in range(-R, R + 1):
            if (dy == 0 and dx <= 0) or dy * dy + dx * dx > R * R: continue
            a1 = (slice(0, H - dy), slice(max(0, -dx), W - max(0, dx))); a2 = (slice(dy, H), slice(max(0, dx), W - max(0, -dx)))
            d = S[(slice(None),) + a1] - S[(slice(None),) + a2]; d = uniform_filter(np.einsum("kij,kij->ij", d, d), 2 * half + 1, mode="nearest") * 2 * npil; g = np.exp(-(dy * dy + dx * dx) / (2 * (R / 1.8) ** 2))
            for n, h in enumerate(hs):
                w = (g * np.exp(-d / h)).astype(F); O[n][(slice(None),) + a1] += w * A[(slice(None),) + a2]; O[n][(slice(None),) + a2] += w * A[(slice(None),) + a1]; O2[n][a1] += w * w * M[a2]; O2[n][a2] += w * w * M[a1]
    return [(o[:-1] * (o[-1] / np.maximum(o2, 1e-6)) + a * m[:, None, None]) / (o[-1] ** 2 / np.maximum(o2, 1e-6) + a) for o, o2 in zip(O, O2)]
# vote
BANK = [(s, s, 0) for s in (.7, 1., 1.4, 2., 2.8, 4., 5.6, 8., 11., 16.)] + [(l, s, d) for l, s in ((3., .6), (6., .8), (8., 2.), (16., 4.)) for d in np.arange(8) * 22.5]
def vote(y, K, a, sets, bank=BANK):
    "sets: list of (reach of the vote in pixels, strength). The vote uses each dot's forecast without itself; the picture uses the full averages"
    Y, M = onehot(y, K); cv = Conv(Y, M); m = mean(y, K); yy = np.maximum(y, 0)[None]; L = []; A = np.concatenate([Y, M[None]])
    for l, s, d in bank:
        k = kernel(l, s, d); o = cv(k); o -= k[k.shape[0] // 2, k.shape[1] // 2] * A; np.maximum(o, 0, out=o); L.append(np.log(np.take_along_axis(o[:-1], yy, 0)[0] + a * m[yy[0]]) * M - np.log(o[-1] + a) * M)
    VV = []
    for r, b in sets: V = np.stack([gaussian_filter(l, r, mode="constant") for l in L]) * (2 * np.pi * r * r * b); V -= V.max(0); np.exp(V, out=V); V /= V.sum(0); VV.append(V)
    out = [0. for _ in sets]                                                  # second pass, to keep memory small
    for n, (l, s, d) in enumerate(bank):
        q = ratio(cv(kernel(l, s, d)), m, a)
        for t in range(len(sets)): out[t] = out[t] + VV[t][n] * q
    return out
# the formula for one random number per pixel (8 pure colours)
def formula(q, C, e):
    on = C > 128; p = [q[on[:, c]].sum(0) for c in range(3)]; o = []
    for k in range(len(C)):
        lo = np.minimum.reduce([p[c] for c in range(3) if on[k, c]]) if on[k].any() else 1.; hi = np.maximum.reduce([p[c] for c in range(3) if not on[k, c]]) if not on[k].all() else 0.; o.append(np.maximum(lo - hi, 0))
    o = np.stack(o); o /= np.maximum(o.sum(0), 1e-6); return (1 - e) * o + e * q
def blocks(H, W, seed=5, b=32):
    n = (-(-H // b), -(-W // b)); g = np.random.default_rng(seed); q = (g.permutation(n[0] * n[1]) % 2 == 0).reshape(n); idx = np.arange(n[0] * n[1]).reshape(n); u = np.ones((b, b), int); return np.kron(q, u)[:H, :W] == 1, np.kron(idx, u)[:H, :W]       # True = for choosing
def leave(y, s): g = np.random.default_rng(1000 + s); return (g.random(y.shape) < .2) & (y >= 0)
def ll(q, y, sel): i, j = np.nonzero(sel); return np.log(q[y[i, j], i, j])
def tvc(y, C, lam, start, steps=250, e=.1):
    "8 pure colours: three densities, the formula for one random number as likelihood (a share e keeps the start's chances, so that nothing is impossible), penalty on slopes"
    K = len(C); on = C > 128; Y, _ = onehot(y, K); Y = torch.tensor(Y); st = torch.tensor(np.asarray(start, F)); p0 = np.stack([start[on[:, c]].sum(0) for c in range(3)]).clip(1e-4, 1 - 1e-4)
    z = torch.tensor(np.log(p0 / (1 - p0)).astype(F)).requires_grad_(True); opt = torch.optim.Adam([z], lr=.08); sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps, .004)
    def chances():
        p = torch.sigmoid(z); o = []
        for k in range(K):
            i = [c for c in range(3) if on[k, c]]; j = [c for c in range(3) if not on[k, c]]; lo = p[i].amin(0) if i else torch.ones_like(p[0]); hi = p[j].amax(0) if j else torch.zeros_like(p[0]); o.append(torch.relu(lo - hi))
        return (1 - e) * torch.stack(o) + e * st, p
    for _ in range(steps):
        q, p = chances(); s = torch.sqrt(p + 1e-5); dy, dx = s[:, 1:, :-1] - s[:, :-1, :-1], s[:, :-1, 1:] - s[:, :-1, :-1]
        L = -(Y * torch.log(q)).sum() + lam * torch.sqrt((dy * dy + dx * dx).sum(0) + 1e-5).sum(); opt.zero_grad(); L.backward(); opt.step(); sch.step()
    with torch.no_grad(): return chances()[0].numpy()
