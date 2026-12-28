"""The lean of BROTHER's thin lines, from pairs of pixels on one line.  CHECKS.txt, 1d.   In the project folder:
OMP_NUM_THREADS=1 nice -n 15 python3 -B analysis/brother-layers/pairs.py > analysis/brother-layers/pairs.txt"""
import sys, numpy as np
sys.path[:0] = ["analysis/brother-layers"]
from lean import picture
from single import plant
KS = (8, 12, 16, 24, 32, 40, 48, 64); D = np.arange(-8, 9); Y, X0 = np.mgrid[:512, :512]
def box(a, k): p = np.pad(a, k // 2, mode="wrap"); c = np.pad(np.cumsum(np.cumsum(p, 0), 1), ((1, 0), (1, 0))); return (c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]) / k / k
def count(g, sign=1, ks=KS):
    """counts by 8 x 8 squares of 64 pixels (place of the middle of the pair), K and d"""
    if sign < 0: g = g[:, ::-1]
    L = g > 10; keep = L & (box(L.astype(float), 13) <= .2); near = (L | np.roll(L, 1, 1) | np.roll(L, -1, 1)); N = np.zeros((64, len(ks), len(D)))
    y, x = np.nonzero(keep)
    for a, K in enumerate(ks):
        i = y + K < 512; r, c = y[i], x[i]
        for b, d in enumerate(D):
            h = keep[r + K, (c - K - d) % 512]; u, v = r[h], c[h]
            if len(u) == 0: continue
            q = np.arange(1, K); way = near[u[:, None] + q, (v[:, None] - np.rint((K + d) * q / K).astype(int)) % 512].mean(1) >= .6; u, v = u[way], v[way]
            m = ((v - (K + d) // 2) % 512); m = m if sign > 0 else 511 - m; np.add.at(N, (((u + K // 2) // 64) * 8 + m // 64, a, b), 1)
    return N
def lean(N, ks=KS):
    """N: counts by K and d. Lean, starting value, and by K: centre and excess"""
    o = np.abs(D) >= 5; i = np.abs(D) <= 3; e = []; w = []
    for n in N: f = np.polyfit(D[o], n[o], 1); x = n[i] - np.polyval(f, D[i]); t = x.sum(); e.append((x * D[i]).sum() / t if t > 0 else 0); w.append(max(t, 0) ** 2)
    e, w, k = np.array(e), np.array(w), np.array(ks, float)
    if w.sum() == 0 or (w > 0).sum() < 3: return np.nan, np.nan, e, np.sqrt(w)
    m = (w * k).sum() / w.sum(); s = (w * (k - m) * (e - (w * e).sum() / w.sum())).sum() / (w * (k - m) ** 2).sum(); return 1 + s, (w * e).sum() / w.sum() - s * m, e, np.sqrt(w)
def error(N, sel, n=500):
    r = np.random.default_rng(2); v = [lean(N[r.choice(sel, len(sel))].sum(0))[0] for _ in range(n)]; return float(np.nanstd(v))
Q = np.arange(64); QY, QX = Q // 8, Q % 8
if __name__ == "__main__":
    I = picture(); g = I.mean(2)
    def tell(n, N, sel):
        s, a, e, w = lean(N[sel].sum(0)); t = w[2]; print(f"  {n:28} lean {s:.4f} +- {error(N, sel):.4f}   start {a:+.2f}   pairs over the ground, 16 rows apart: {t:.0f}, 64 apart: {w[-1]:.0f}" if t >= 50 else f"  {n:28} too few pairs ({t:.0f})")
    for sg, nm in ((1, '"/" LINES'), (-1, '"\\" LINES')):
        N = count(g, sg); print(nm); tell("whole", N, Q); tell("upper half", N, Q[QY < 4]); tell("lower half", N, Q[QY >= 4])
        for j, n in enumerate(("red", "green", "blue")): tell(n, count(I[..., j], sg), Q)
        for t in range(4): tell(f"rows {t * 128} to {t * 128 + 127}", N, Q[QY // 2 == t])
        for a in range(4):
            for b in range(4): tell(f"square row {a * 128}, column {b * 128}", N, Q[(QY // 2 == a) & (QX // 2 == b)])
        print("  centre by K:", dict(zip(KS, np.round(lean(N.sum(0))[2], 3).tolist()))); print("  counts at d = -4 .. 4"); [print(f"    {K:3}", n[4:13].astype(int)) for K, n in zip(KS, N.sum(0))]
    print("CONTROLS, 60 segments, 20 seeds"); r = np.random.default_rng(11)
    for nm, M in (("mirrored", I[:, ::-1]), ("as it is", I)):
        own = count(M.mean(2)).sum(0)
        for s in (.97, .99, 1., 1.01):
            v = [count(plant(M, s, r).mean(2)).sum(0) for _ in range(20)]; m = [lean(x - own)[0] for x in v]; print(f"  {nm}, planted {s:.2f}: {np.mean(m):.4f} +- {np.std(m):.4f}   pairs 16 rows apart {np.mean([lean(x - own)[3][2] for x in v]):.0f}", flush=True)
