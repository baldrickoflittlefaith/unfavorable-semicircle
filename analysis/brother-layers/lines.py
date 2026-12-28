"""The lean of BROTHER's slanted lines, line by line.  CHECKS.txt, 1b.   In the project folder:
OMP_NUM_THREADS=1 nice -n 15 python3 -B analysis/brother-layers/lines.py > analysis/brother-layers/lines.txt"""
import sys, numpy as np
sys.path[:0] = ["analysis/brother-layers"]
from lean import picture, ground, SQ
S = np.round(np.arange(.90, 1.1001, .005), 3); H = 64; R = np.arange(H)
OFF = np.round(S[:, None] * R).astype(int)
def score(L):
    """L: lit or not. (windows, leans, start columns): share lit on the path less the share within 20 pixels"""
    p = np.pad(L, ((0, 0), (20, 20)), mode="wrap"); c = np.cumsum(np.pad(p, ((0, 0), (1, 0))), 1); v = L - (c[:, 41:] - c[:, :-41]) / 41; T = range(0, 449, 32); C = np.arange(512)
    return np.stack([np.stack([v[t + R[:, None], (C[None] - o[:, None]) % 512].mean(0) for o in OFF]) for t in T])
def fit(L, t, s, c):
    a, b = c, s
    for _ in range(3):
        x = a - b * R; k = np.rint(x).astype(int)[:, None] + np.arange(-3, 4); d = k - x[:, None]; m = (L[t + R[:, None], k % 512] > 0) & (np.abs(d) <= 2)
        r = np.repeat(R, 7).reshape(H, 7)[m]
        if len(r) < 10 or np.ptp(r) < 30: return None
        q = np.polyfit(r, k[m], 1); a, b = q[1], -q[0]
    return b, a, int(m.sum())
def lines(g, thr, sign=1):
    """list of (window start, column at its first row, lean, score, lit pixels). sign -1: the picture is mirrored first, columns are those of the mirrored picture"""
    L = (g[:, ::-1] if sign < 0 else g) > 40; L = L.astype(float); Z = score(L); o = []
    for w, z in enumerate(Z):
        z = z.copy()
        while z.max() > thr:
            i, c = np.unravel_index(z.argmax(), z.shape); f = fit(L, 32 * w, S[i], c); top = z[i, c]
            for j in range(len(S)): d = c - OFF[i, H // 2] + OFF[j, H // 2] + np.arange(-4, 5); z[j, d % 512] = -1
            if f and .85 < f[0] < 1.15: o.append((32 * w, f[1] % 512, f[0], top, f[2]))
    return np.array(o).reshape(-1, 5)
def threshold(I, n=10):
    r = np.random.default_rng(3); return max(score((ground(I, r).mean(2) > 40).astype(float)).max() for _ in range(n))
def tell(n, x, r=np.random.default_rng(1)):
    if len(x) < 5: print(f"  {n:30} {len(x):4} lines, too few"); return
    e = np.std([np.median(r.choice(x, len(x))) for _ in range(500)]); q = np.quantile(x, [.25, .5, .75]); print(f"  {n:30} {len(x):4} lines   median lean {q[1]:.4f} +- {e:.4f}   middle half {q[0]:.4f} to {q[2]:.4f}   within 0.005 of 1: {(np.abs(x - 1) < .005).mean():.2f}")
def plant(M, s, n, r, L):
    o = M.copy()
    for _ in range(n): m = r.integers(40, 161); y = r.integers(-60, 500) + np.arange(m); x = np.floor(r.random() * 512 - s * (y - y[0])).astype(int) % 512; k = (y >= 0) & (y < 512); o[y[k], x[k]] = L[r.integers(len(L), size=k.sum())]
    return o
if __name__ == "__main__":
    I = picture(); g = I.mean(2); thr = threshold(I); print(f"mark for a line, the best of 10 copies with slid rows: {thr:.3f}"); ALL = {}
    for sg, nm in ((1, '"/" LINES'), (-1, '"\\" LINES')):
        X = lines(g, thr, sg); ALL[sg] = X; print(nm); x = X[:, 2]; mid = X[:, 1] - x * 32; mid = (mid if sg > 0 else 511 - mid) % 512; tell("whole", x)
        tell("upper half", x[X[:, 0] <= 192]); tell("lower half", x[X[:, 0] >= 256])
        for j, n in enumerate(("red", "green", "blue")): tell(n, lines(I[..., j], thr, sg)[:, 2])
        for t in range(0, 512, 64): tell(f"rows {t} to {t + 63}", x[X[:, 0] == t])
        for a in range(4):
            for b in range(4): tell(f"square row {a * 128}, column {b * 128}", x[((X[:, 0] + 32) // 128 == a) & (mid // 128 == b)])
        print("  the 12 strongest (first row, lean, score, lit pixels):", [(int(a), round(s, 3), round(z, 2), int(n)) for a, _, s, z, n in X[np.argsort(-X[:, 3])[:12]]])
    print("ROWS K APART INSIDE SINGLE VIDEOS: number of the 32 videos whose best shift (of -K-3 to -K+3) is exactly -K, and mean best shift + K")
    p = np.minimum(g, np.quantile(g, .97)); p = p - np.stack([np.convolve(np.r_[q[-20:], q, q[:20]], np.ones(41) / 41, "valid") for q in p])
    for K in (2, 4, 6, 8, 10, 12, 14):
        z = []
        for i in range(32): a, b = int(np.ceil(8196 * i / 512)), min(512, 8196 * (i + 1) // 512); z.append(np.argmax([(p[a:b - K] * np.roll(p[a + K:b], K + d, 1)).sum() for d in range(-3, 4)]) - 3)
        print(f"  K {K:2}: {sum(v == 0 for v in z)} of 32, mean {np.mean(z):+.3f}")
    print("ROWS K APART, WHOLE PICTURE: likeness at shifts -K+1, -K, -K-1, -K-2")
    for K in (16, 32, 48, 64, 80, 96, 128): print(f"  K {K:3}:", [round(float(np.corrcoef(p[:512 - K].ravel(), np.roll(p[K:], K + d, 1).ravel())[0, 1]), 4) for d in (-1, 0, 1, 2)])
    print("CONTROLS, in BROTHER mirrored, 60 segments, 20 seeds"); M = I[:, ::-1]; own = lines(M.mean(2), thr)[:, 2]; print("  mirrored, nothing planted:", len(own), "lines"); C = I.reshape(-1, 3); C = C[C.sum(1) > 150]; r = np.random.default_rng(11)
    for s in (.97, .99, 1., 1.01):
        v = [lines(plant(M, s, 60, r, C).mean(2), thr)[:, 2] for _ in range(20)]; m = [np.median(x) for x in v]; a = np.concatenate(v); print(f"  planted {s:.2f}: {np.mean([len(x) for x in v]):.0f} lines each; medians {np.mean(m):.4f} +- {np.std(m):.4f}; single lines, middle half {np.quantile(a, .25):.4f} to {np.quantile(a, .75):.4f}, within 0.005 of 1: {(np.abs(a - 1) < .005).mean():.2f}", flush=True)
