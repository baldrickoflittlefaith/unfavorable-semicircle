"""The lean of BROTHER's slanted lines, from single lines on dark ground.  CHECKS.txt, 1c.   In the project folder:
OMP_NUM_THREADS=1 nice -n 15 python3 -B analysis/brother-layers/single.py > analysis/brother-layers/single.txt"""
import sys, numpy as np
sys.path[:0] = ["analysis/brother-layers"]
from lean import picture
S = np.round(np.arange(.90, 1.1001, .01), 2); H = 32; R = np.arange(H); C = np.arange(512); OFF = np.round(S[:, None] * R).astype(int)
def lines(g, sign=1):
    """rows: first row, last row, lean, column at row 0 of the fit, lit pixels, spread of the lit pixels about the line, all on one exact diagonal (1/0)"""
    L = (g[:, ::-1] if sign < 0 else g) > 10; o = []
    p = np.pad(L.astype(float), ((0, 0), (6, 6)), mode="wrap"); near = sum(p[:, 6 + d:518 + d] for d in range(-6, 7) if abs(d) > 1) / 10
    for t in range(0, 512 - H + 1, 16):
        q = [(C[None] - f[:, None]) % 512 for f in OFF]; on = np.stack([L[t + R[:, None], i].mean(0) for i in q]); off = np.stack([near[t + R[:, None], i].mean(0) for i in q]); z = np.where((on >= .45) & (off <= .15), on - off, 0)
        while z.max() > 0:
            i, c = np.unravel_index(z.argmax(), z.shape)
            for j in range(len(S)): z[j, (c - OFF[i, 16] + OFF[j, 16] + np.arange(-2, 3)) % 512] = 0
            a, b = c + S[i] * t, S[i]; lo, hi = t, t + H; bad = False
            def hit(r): x = np.rint(a - b * r).astype(int); return np.stack([L[r, (x + d) % 512] for d in (-1, 0, 1)]).any(0)
            def refit():
                r = np.arange(lo, hi); x = a - b * r; k = np.rint(x).astype(int)[:, None] + np.arange(-2, 3); d = k - x[:, None]; m = L[r[:, None], k % 512] & (np.abs(d) <= 1.5); rr = np.repeat(r, 5).reshape(-1, 5)[m]; return rr, k[m]
            for _ in range(80):
                rr, k = refit()
                if len(rr) < 12: bad = True; break
                f = np.polyfit(rr, k, 1); b, a = -f[0], f[1]; old = (lo, hi)
                if lo >= 8 and hit(np.arange(lo - 8, lo)).sum() >= 3: lo -= 8
                if hi <= 504 and hit(np.arange(hi, hi + 8)).sum() >= 3: hi += 8
                if (lo, hi) == old: break
            if bad: continue
            rr, k = refit(); f = np.polyfit(rr, k, 1); e = k - np.polyval(f, rr); d = np.unique(k + rr); o.append((rr.min(), rr.max(), -f[0], f[1], len(rr), e.std(), len(d) == 1))
    o.sort(key=lambda v: -(v[1] - v[0])); keep = []
    for v in o:
        if v[1] - v[0] < H - 1 or not .88 < v[2] < 1.12: continue
        if all(min(v[1], w[1]) - max(v[0], w[0]) < 8 or abs((v[3] - w[3] - (v[2] - w[2]) * (max(v[0], w[0]) + min(v[1], w[1])) / 2 + 256) % 512 - 256) > 2 for w in keep): keep.append(v)
    return np.array(keep, float).reshape(-1, 7)
def mean(X, r=np.random.default_rng(1)):
    w = (X[:, 1] - X[:, 0]) ** 2 * X[:, 4]; f = lambda i: (X[i, 2] * w[i]).sum() / w[i].sum(); n = len(X); return f(np.arange(n)), np.std([f(r.integers(n, size=n)) for _ in range(1000)])
def tell(n, X, file=None):
    if len(X) < 5: print(f"  {n:30} {len(X):4} lines, not read"); return
    m, e = mean(X); print(f"  {n:30} {len(X):4} lines   lean {m:.4f} +- {e:.4f}   median {np.median(X[:, 2]):.4f}   middle half {np.quantile(X[:, 2], .25):.4f} to {np.quantile(X[:, 2], .75):.4f}   on one exact diagonal: {int(X[:, 6].sum())}   longest {int((X[:, 1] - X[:, 0]).max() + 1)} rows")
def plant(M, s, r, n=60):
    c = M.reshape(-1, 3); c = c[c.mean(1) > 10]; o = M.copy()
    for _ in range(n): m = r.integers(20, 101); y = r.integers(0, 512 - m) + np.arange(m); x = np.floor(r.random() * 512 - s * (y - y[0])).astype(int) % 512; k = r.random(m) < .8; o[y[k], x[k]] = c[r.integers(len(c), size=k.sum())]
    return o
def new(X, own): return X[[all(min(v[1], w[1]) < max(v[0], w[0]) or abs((v[3] - v[2] * v[0:2].mean() - w[3] + w[2] * v[0:2].mean() + 256) % 512 - 256) > 4 for w in own) for v in X]] if len(X) else X
if __name__ == "__main__":
    I = picture(); g = I.mean(2)
    for sg, nm in ((1, '"/" LINES'), (-1, '"\\" LINES')):
        X = lines(g, sg); print(nm); tell("whole", X); y = X[:, :2].mean(1); x = (X[:, 3] - X[:, 2] * y) % 512; x = x if sg > 0 else 511 - x
        tell("upper half", X[y < 256]); tell("lower half", X[y >= 256]); [tell(n, lines(I[..., j], sg)) for j, n in enumerate(("red", "green", "blue"))]
        for t in range(0, 512, 128): tell(f"rows {t} to {t + 127}", X[(y // 128) == t // 128])
        for t in range(0, 512, 128): tell(f"columns {t} to {t + 127}", X[(x // 128) == t // 128])
        for a in range(4):
            for b in range(4): tell(f"square row {a * 128}, column {b * 128}", X[(y // 128 == a) & (x // 128 == b)])
        print("  the 25 longest: first row, last row, column at mid, lean, lit pixels, spread"); o = np.argsort(X[:, 0] - X[:, 1])[:25]; print("\n".join(f"    {int(X[i, 0]):4}{int(X[i, 1]):4}{x[i]:7.1f}{X[i, 2]:8.4f}{int(X[i, 4]):5}{X[i, 5]:6.2f}" for i in o))
    print("CONTROLS: 60 planted segments, 20 seeds"); r = np.random.default_rng(11)
    for nm, M in (("mirrored", I[:, ::-1]), ("as it is", I)):
        own = lines(M.mean(2)); print(" ", nm, "own lines:", len(own))
        for s in (.97, .99, 1., 1.01):
            v = [new(lines(plant(M, s, r).mean(2)), own) for _ in range(20)]; m = [mean(x)[0] for x in v]; a = np.concatenate(v); print(f"    planted {s:.2f}: {len(a) / 20:.0f} lines each; lean {np.mean(m):.4f} +- {np.std(m):.4f}; middle half of the lines {np.quantile(a[:, 2], .25):.4f} to {np.quantile(a[:, 2], .75):.4f}; on one exact diagonal {a[:, 6].mean():.2f}", flush=True)
