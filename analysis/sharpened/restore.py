"""Undoing with cut pixels.   nice PY -B analysis/sharpened/restore.py FOLDERS_WITH_PHOTOGRAPHS > analysis/sharpened/restore.txt"""
from lib import *
F = {"9/-1": I3 + o8, "5/-1": I3 + o4}; lap = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0.]]); C = lambda a, K: correlate(a, K, mode="nearest")
def undo(y, K, m=None, steps=400, lam=.001):
    "one channel; returns x"
    m = np.ones(y.shape) if m is None else m; x = np.clip(gf(y, 1), 0, 255); z = x.copy(); t = 1; L = np.abs(K).sum() ** 2 + 64 * lam
    for _ in range(steps):
        r = (C(z, K) - y) * m; r[(y >= 254) & (r > 0)] = 0; r[(y <= 1) & (r < 0)] = 0; n = np.clip(z - (C(r, K) + lam * C(C(z, lap), lap)) / L, 0, 255); t2 = (1 + (1 + 4 * t * t) ** .5) / 2; z = n + (t - 1) / t2 * (n - x); x, t = n, t2
    return x
res = lambda x, y, K: np.sqrt(np.mean((np.clip(C(x, K), 0, 255) - y) ** 2)) / max(y.std(), 1)
cor = lambda a, b: np.corrcoef(a.ravel(), b.ravel())[0, 1]
if __name__ == "__main__":
    U = {k: a[:200, :200] for k, a in photos(sys.argv[1:]).items()}; NO = lambda a: q8(a[..., 1] + np.random.default_rng(1).normal(0, 40, a.shape[:2]))
    for f, K in F.items():
        for n in (1, 2):
            g, r = [], []
            for a in U.values():
                y = video(times(a, K, n))[..., 1]; x = y
                for _ in range(n): x = undo(x, K)
                g.append((cor(y, a[..., 1]), cor(x, a[..., 1]))); r.append(res(undo(y, K), y, K))
            g = np.array(g); print(f"{f} x{n} | likeness with the source: sharpened {np.median(g[:, 0]):.3f}, undone {np.median(g[:, 1]):.3f} | better by 0.1 in {(g[:, 1] - g[:, 0] >= .1).mean():.2f}, worse in {(g[:, 1] < g[:, 0]).mean():.2f} | residual {np.median(r):.4f}, highest {max(r):.4f}", flush=True)
        r = [res(undo(video(a)[..., 1], K), video(a)[..., 1], K) for a in U.values()]; print(f"{f} | untouched photographs, residual {np.median(r):.4f}, highest {max(r):.4f}", flush=True); 
        s = [res(undo(NO(a), K), NO(a), K) for a in U.values()]; print(f"{f} | the same with noise of 40, residual {np.median(s):.4f}, highest {max(s):.4f}", flush=True)
        for n in ("FOND lines", "LOYAL", "LOCK"):
            a, m = real()[n]; a = a[:200, :200]; print(f"{f} | {n}, residual by channel", [round(res(undo(a[..., c], K), a[..., c], K), 4) for c in range(3)], flush=True)
    x = np.arange(-8, 9); g = np.exp(-x * x / 8.); g = np.outer(g, g) / g.sum() ** 2; O = np.zeros((17, 17)); O[8, 8] = 1
    for m, n in ((1, 10), (3, 6), (3, 3)):
        K = (1 + m) * O - m * g; o = []
        for a in U.values():
            a = a[:120, :120]; y = video(times(a, K, n))[..., 1]; x = y; t = a[..., 1]
            for _ in range(n): x = undo(x, K, steps=100)
            o.append((cor(y, t), cor(x, t), cor(gf(y, 2), t)))
        o = np.array(o); print(f"unsharp 2, {m} x{n} | likeness with the source: sharpened, undone, blurred {np.median(o, 0).round(3).tolist()} | better by 0.1: undone {(o[:, 1] - o[:, 0] >= .1).mean():.2f}, blurred {(o[:, 2] - o[:, 0] >= .1).mean():.2f}", flush=True)
