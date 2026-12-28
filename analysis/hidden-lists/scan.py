"""Looks for a line at 1/6, 1/4 and 1/3 of a cycle a pixel in every colour list. Marks in CHECKS.txt.
Run: OMP_NUM_THREADS=1 nice python3 -B analysis/hidden-lists/scan.py PART PARTS > OUT"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import sys, warnings, numpy as np
from lists import lists
warnings.filterwarnings("ignore")
def signals(x):
    "steps and values; nan where a pixel is left out"
    x = x.astype(np.float32); n = np.linalg.norm(x, axis=1); ok = (x.min(1) >= 12); u = np.where(ok[:, None], x / np.maximum(n, 1)[:, None], np.nan) * 100
    ang = lambda a, b: np.where(np.maximum(x[:, a], x[:, b]) >= 25, np.arctan2(x[:, a], x[:, b]), np.nan)
    p = {"rg": ang(0, 1), "rb": ang(0, 2), "gb": ang(1, 2)}
    h = np.where(x.max(1) - x.min(1) >= 12, np.arctan2(np.sqrt(3) * (x[:, 1] - x[:, 2]), 2 * x[:, 0] - x[:, 1] - x[:, 2]), np.nan)
    y = x @ np.float32([.299, .587, .114])
    out = {"values rgb": x, "values direction": u, "values hue": np.c_[np.cos(h), np.sin(h)], "values light": y[:, None]}
    st = lambda v: np.r_[np.linalg.norm(np.diff(v, axis=0), axis=1), np.nan]
    S = {"rgb": st(x), "direction": st(u), "hue": np.r_[np.abs(np.angle(np.exp(1j * np.diff(h)))), np.nan], "light": st(y[:, None])}
    for k, v in p.items(): S[k] = st(v[:, None])
    for k, v in S.items(): out["steps " + k] = np.log(v + .02 * np.nanmedian(v[v > 0]) + 1e-6)[:, None] if (v > 0).any() else v[:, None]
    return out
def spectrum(v, L, start, F):
    "v: n x c. start: first pixels of the blocks. Ratio of the power at each frequency F to the mean of its neighbours, block by block"
    t = np.arange(L); w = np.hanning(L + 1)[:L].astype(np.float32); E = np.exp(-2j * np.pi * np.outer(t, F)).astype(np.complex64) * w[:, None]
    P = np.zeros((len(start), len(F)), np.float32); good = np.zeros(len(start), bool)
    for a in range(0, len(start), 512):
        b = v[start[a:a + 512, None] + t]; ok = np.isfinite(b).all(2); g = ok.mean(1) >= .3; good[a:a + 512] = g; o = ok[..., None]
        m = np.where(o, b, 0).sum(1, keepdims=True) / np.maximum(ok.sum(1), 1)[:, None, None]; b = np.where(o, b - m, 0)
        s = np.sqrt((b ** 2).sum(1, keepdims=True) / np.maximum(ok.sum(1), 1)[:, None, None]); b = np.clip(b, -3 * s, 3 * s)
        P[a:a + 512] = sum(np.abs(b[..., c] @ E) ** 2 for c in range(b.shape[2]))
    return P, good
def windows(R, good):
    "best score over runs of blocks (first axis = order). R: blocks x frequencies"
    R = np.where(good[:, None], R, 1.) - 1; R = np.minimum(R, 12); c = np.r_[np.zeros((1, R.shape[1])), np.cumsum(R, 0)]; g = np.r_[0, np.cumsum(good)]; best = np.full(R.shape[1], -9.); at = [None] * R.shape[1]; n = 1; N = len(R)
    while True:
        a = np.unique(np.r_[np.arange(0, N - n + 1, max(1, n // 2)), N - n]); m = np.maximum(g[a + n] - g[a], 1); z = (c[a + n] - c[a]) / np.sqrt(m)[:, None]; i = z.argmax(0)
        for j in np.flatnonzero(z[i, range(len(i))] > best): best[j] = z[i[j], j]; at[j] = (int(a[i[j]]), n)
        if n == N: return best, at
        n = min(2 * n, N)
def readings(x, W, r):
    "name, pixels, block length, starts, columns of blocks (1 = a plain run)"
    def run(y, L=240): return y, L, np.arange(0, len(y) - L + 1, L), 1
    yield ("whole", *run(x))
    for k in (0, 1): yield (f"pixels {k}::2", *run(x[k::2]))
    W = float(W)
    if W and W == int(W) and len(x) >= 8 * W:
        W = int(W); p = x[:len(x) // W * W].reshape(-1, W, 3)
        def rows(q):
            h, w = q.shape[:2]; L = 120 if w >= 120 else 60
            if w < L or h < 4: return None
            c = np.unique(np.r_[np.arange(0, w - L + 1, L), w - L]); return q.reshape(-1, 3), L, (c[:, None] + np.arange(h) * w).ravel(), len(c)
        for n, q in (("rows", p), ("columns", p.transpose(1, 0, 2)), ("rows 0::2", p[::2]), ("rows 1::2", p[1::2]), ("columns 0::2", p[:, ::2].transpose(1, 0, 2)), ("columns 1::2", p[:, 1::2].transpose(1, 0, 2)),
                     ("rows, columns 0::2", p[:, ::2]), ("rows, columns 1::2", p[:, 1::2]), ("columns, rows 0::2", p[::2].transpose(1, 0, 2)), ("columns, rows 1::2", p[1::2].transpose(1, 0, 2))):
            z = rows(q)
            if z: yield (n, *z)
def fold(f): f = f % 1; return min(f, 1 - f)
if __name__ == "__main__":
    part, parts = int(sys.argv[1]), int(sys.argv[2])
    print("list|pixels|reading|signal|period|score|window (first block, blocks, column)|highest control|its frequency|blocks|passed")
    for i, (name, x, W, r) in enumerate(lists()):
        if i % parts != part: continue
        for rd, y, L, start, cols in readings(x, W, r):
            T = [fold(r * h / m) if rd in ("whole",) else fold(1 / m) for m, h in ((6, 1), (4, 1), (3, 1))]
            grid = np.arange(1, L // 2) / L; F = np.r_[T, grid]
            if len(start) < 2: continue
            for s, v in signals(y).items():
                P, good = spectrum(v, L, start, F)
                if good.sum() < 2: continue
                Q = P[:, 3:]
                R = np.empty_like(P)
                for j, f in enumerate(F):
                    d = np.abs(grid - f) * L; q = (d > 2.4) & (d < 9.6); m = Q[:, q].mean(1); R[:, j] = np.where(m > 0, P[:, j] / np.maximum(m, 1e-12), 1)
                n = len(start) // cols; best = np.full(len(F), -9.); at = [None] * len(F)
                for c in list(range(cols)) + ([None] if cols > 1 else []):
                    if c is None: A = np.arange(len(start)).reshape(cols, n).T.ravel()
                    else: A = np.arange(c * n, (c + 1) * n)
                    b, a = windows(R[A], good[A])
                    for j in np.flatnonzero(b > best): best[j] = b[j]; at[j] = (*a[j], "all" if c is None else c)
                known = np.array([fold(h / m) for m in (3, 4, 6) for h in (1, 2)] + T); far = np.array([np.abs(known - f).min() * L > 2.4 and 6 / L < f < .5 - 3 / L for f in grid])
                cc = best[3:][far]; top = cc.max(); tf = grid[far][cc.argmax()]
                for j, m in enumerate((6, 4, 3)): print(f"{name}|{len(x)}|{rd}|{s}|{m}|{best[j]:.2f}|{at[j]}|{top:.2f}|{tf:.4f}|{good.sum()}|{'YES' if best[j] > top and best[j] >= 8 else ''}", flush=True)
