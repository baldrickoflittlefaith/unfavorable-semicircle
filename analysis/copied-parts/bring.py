"""Later addition A: BRING and its own quarter turn   -> bring.txt.   PY -B analysis/copied-parts/bring.py (project folder)"""
import numpy as np
from scipy.ndimage import gaussian_filter as G
log = open("analysis/copied-parts/bring.txt", "w") if __name__ == "__main__" else None
def say(*a): print(*a); print(*a, file=log, flush=True)
X = np.fromfile("viewer/composites/one-offs/bring.rgb", np.uint8).reshape(-1, 3).astype(float)
def lay(start, W, v=X):
    g = np.full((W * W, v.shape[1]), np.nan); k = np.arange(len(v)) * 2 - start; ok = (k >= 0) & (k < W * W); g[k[ok]] = v[ok]; return g.reshape(W, W, -1)
def less(z):
    ok = np.isfinite(z); f = np.where(ok, z, 0); return np.where(ok, z - G(f, 4) / np.maximum(G(ok.astype(float), 4), 1e-3), np.nan)
def like(a, b): k = np.isfinite(a) & np.isfinite(b); return (np.corrcoef(a[k], b[k])[0, 1], int(k.sum())) if k.sum() > 300 else (0, int(k.sum()))
kinds = {"brightness": lambda x: x.max(2), "red - green": lambda x: x[..., 0] - x[..., 1], "green - blue": lambda x: x[..., 1] - x[..., 2]}
if __name__ == "__main__":
    A = sorted(((like(*(lambda z: (z, np.rot90(z)))(less(lay(s, W).max(2)))) + (s, W)) for s in range(13) for W in range(141, 154)), reverse=True)
    say("A1 likeness with its own quarter turn, best (likeness, pairs, left out at the start, width):", *[(round(a[0], 3),) + a[1:] for a in A[:4]])
    P = lay(3, 147); say("shown pixels", int(np.isfinite(P[..., 0]).sum()))
    def moves(z, name, inner=None):
        if inner: z = z.copy(); z[:inner] = z[-inner:] = np.nan; z[:, :inner] = z[:, -inner:] = np.nan
        n = 300; F = lambda a: np.fft.rfft2(a, (n, n)); K = np.isfinite(z).astype(float); D = np.nan_to_num(z); D = D - D.sum() / K.sum() * K; R = []; sd = D[K > 0].std()
        for m in (0, 1):
            for q in range(4):
                t = lambda a: np.rot90(a[:, ::-1] if m else a, q); c = np.fft.irfft2(F(D) * np.conj(F(t(D))), (n, n)); k = np.fft.irfft2(F(K) * np.conj(F(t(K))), (n, n)); u = c / np.sqrt(np.maximum(k, 1)) / sd**2; u[k < (1000 if inner else 3000)] = -9
                if (m, q) == (0, 0): e = np.minimum(np.arange(n), n - np.arange(n)); u[np.maximum(e[:, None], e[None]) <= 3] = -9
                for i in np.argsort(-u.ravel())[:3]: dy, dx = divmod(int(i), n); R.append((round(float(u.flat[i]), 1), round(float(u.flat[i] / np.sqrt(k.flat[i])), 3), "mirrored" if m else "plain", 90 * q, ((dy + 150) % n - 150, (dx + 150) % n - 150), int(round(k.flat[i]))))
        R.sort(reverse=True); say(f"{name}{', inner ' + str(147 - 2 * inner) if inner else ''}: best (units of chance, likeness, position, move, pairs)"); [say("    ", *r) for r in R[:6]]
    for k, f in kinds.items(): moves(less(f(P)), "A2/A4 " + k)
    for k, f in kinds.items(): moves(less(f(P)), "A5 " + k, 30)
    z = less(P.max(2)); rng = np.random.default_rng(1); y, x = np.mgrid[:147, :147] - 73; first = (y < 0) & (x <= 0)
    for q in range(4):
        w = np.rot90(z, 1); reg = np.rot90(first, q); L = like(np.where(reg, z, np.nan), w)[0]; O = []
        while len(O) < 200:
            d = rng.integers(-10, 11, 2) * 2
            if d.any(): O.append(like(np.where(reg, z, np.nan), np.roll(w, tuple(d), (0, 1)))[0])
        say(f"A3 quarter {q}: likeness {L:.3f}, at 200 moves at most {max(O):.3f}")
    r = np.rot90(P); k = np.isfinite(P[..., 0]) & np.isfinite(r[..., 0]); a, b = P[k], r[k]
    c = lambda v: (v > 85).astype(int) + (v > 170); say("steps dark/middle/bright of each channel (rows) against the turned one (columns), observed / expected if independent")
    for i in range(3): H = np.histogram2d(c(a)[:, i], c(b)[:, i], bins=3)[0]; say("   ", "RGB"[i], np.round(H / (H.sum(0) * H.sum(1)[:, None] / H.sum()), 2).tolist(), H.astype(int).tolist())
