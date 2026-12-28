"""Separate check: where in STEM does a square subdivided five times fit, in Blender 2.78's order?   python lead_check.py
The square is subdivided here on a grid (Catmull-Clark, boundary rule), not with the other programs of this folder.
Order of the 1,024 small faces: quarter by quarter, 16 rows of 16. All 32 ways of walking the quarters are tried
at EVERY start in the first 49,038 groups of six frames. Score: share of the spread that a turn and one scale explain."""
import numpy as np
def finer(V):
    n = len(V); f = (V[1:, 1:] + V[:-1, 1:] + V[1:, :-1] + V[:-1, :-1]) / 4; O = np.zeros((2 * n - 1, 2 * n - 1, 2)); O[1::2, 1::2] = f
    h = (V[1:] + V[:-1]) / 2; w = (V[:, 1:] + V[:, :-1]) / 2; O[1::2, ::2] = h; O[::2, 1::2] = w
    O[1::2, 2:-1:2] = (h[:, 1:-1] + (f[:, 1:] + f[:, :-1]) / 2) / 2; O[2:-1:2, 1::2] = (w[1:-1] + (f[1:] + f[:-1]) / 2) / 2; O[::2, ::2] = V
    if n > 2:
        F = (f[1:, 1:] + f[1:, :-1] + f[:-1, 1:] + f[:-1, :-1]) / 4; M = (h[1:, 1:-1] + h[:-1, 1:-1] + w[1:-1, 1:] + w[1:-1, :-1]) / 4; O[2:-1:2, 2:-1:2] = (F + 2 * M + V[1:-1, 1:-1]) / 4
    r = [(0, k) for k in range(n)] + [(k, n - 1) for k in range(1, n)] + [(n - 1, k) for k in range(n - 2, -1, -1)] + [(k, 0) for k in range(n - 2, 0, -1)]; R = np.array([V[a] for a in r]); S = .75 * R + .125 * (np.roll(R, 1, 0) + np.roll(R, -1, 0))
    for a, s in zip(r, S): O[2 * a[0], 2 * a[1]] = s
    return O
V = np.array([[[x, y] for y in (-1., 1.)] for x in (-1., 1.)])
for _ in range(5): V = finer(V)
C = (V[1:, 1:] + V[:-1, 1:] + V[1:, :-1] + V[:-1, :-1]) / 4; reach = np.linalg.norm(V[0], axis=1); print("subdivided square: rim from the middle, least %.3f most %.3f" % (reach.min(), reach.max()))
def walks():
    for first in range(4):
        for way in (1, -1):
            for swap in (0, 1):
                for out in (1, 0):
                    P = []
                    for k in range(4):
                        t = np.rot90(np.arange(1024).reshape(32, 32), first + way * k); q = t[16:, 16:]; q = q if out else q[::-1, ::-1]; q = q.T if (swap ^ (k % 2 if way < 0 else 0) * 0) else q; P.append(q.ravel())
                    yield (first, way, swap, out), np.concatenate(P)
D = np.fromfile("viewer/composites/one-offs/stem.rgb", np.uint8).reshape(-1, 3).astype(float); G = D[:6 * 49038].reshape(-1, 6, 3).mean(1); G[:7] = G[7:].mean(0); G -= G.mean(0); n = 1 << 17; FG = np.fft.rfft(G, n, axis=0); one = np.fft.rfft(np.ones(1024), n)
roll = lambda x: np.fft.irfft(np.fft.rfft(x, n, axis=0) * np.conj(one)[:, None], n, axis=0)[:len(G) - 1023]; m = roll(G) / 1024; spread = roll(G ** 2).sum(1) - 1024 * (m ** 2).sum(1); found = []
def scan(M):
    M = M - M.mean(0); K = np.stack([np.fft.irfft(FG[:, a] * np.conj(np.fft.rfft(M[:, b], n)), n)[:len(m)] for a in range(3) for b in range(2)], 1).reshape(-1, 3, 2); return np.linalg.svd(K, compute_uv=False).sum(1) ** 2 / (M ** 2).sum() / spread
best = np.zeros(len(m)); who = np.zeros(len(m), int); W = list(walks())
for i, (w, o) in enumerate(W): s = scan(C.reshape(-1, 2)[o]); k = s > best; best[k] = s[k]; who[k] = i
b = best.copy()
for _ in range(22): k = int(b.argmax()); found.append((k, round(float(b[k]), 3), W[who[k]][0])); b[max(0, k - 200):k + 200] = 0
for f in found: print("start %6d  explained %.3f  walk (first quarter, way round, rows or columns, from the middle) %s" % f)
g = scan(C.reshape(-1, 2)); print("rival, 32 rows of 32: best %.3f" % g.max()); r = scan(C.reshape(-1, 2)[np.random.default_rng(1).permutation(1024)]); print("shuffled places: best %.3f" % r.max())
