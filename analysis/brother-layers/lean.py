"""How far do BROTHER's slanted lines move sideways in one row?  Marks: CHECKS.txt, part 1.   Run in the project folder:
OMP_NUM_THREADS=1 nice -n 15 python3 -B analysis/brother-layers/lean.py > analysis/brother-layers/lean.txt"""
import sys, numpy as np
sys.path[:0] = ["analysis/brother-texture", "analysis/pictures-study"]
K = np.arange(20, 129)
def picture():
    from layout import blocks, exact; return exact(blocks()).reshape(512, 512, 3)
def prepare(g):
    g = np.minimum(g, np.quantile(g, .97)); p = np.pad(g, ((0, 0), (20, 20)), mode="wrap"); c = np.cumsum(np.pad(p, ((0, 0), (1, 0))), 1); return g - (c[:, 41:] - c[:, :-41]) / 41
def energy(a, S, H=64):
    """a: prepared picture. For every lean in S (pixels to the left in one row): the summed squares after sliding the rows back"""
    F = np.fft.rfft(a, axis=1)[:, K]; F = np.pad(F, ((H // 2, H // 2), (0, 0))); h = np.hanning(H + 2)[1:-1]; P = np.exp(-2j * np.pi * np.asarray(S)[:, None, None] * np.arange(H)[None, :, None] * K / 512) * h[None, :, None]; E = np.zeros(len(S))
    for t in range(0, len(F) - H + 1, H // 2):
        w = F[t:t + H]
        if np.abs(w).any(): E += (np.abs(np.einsum("srk,rk->sk", P, w)) ** 2).sum(1)
    return E
SCAN = np.round(np.arange(.2, 3.001, .01), 3); FLAT = np.round(np.arange(-.2, .2001, .01), 3)
def lean(a, H=64, scan=SCAN, sign=1):
    """best lean and contrast. sign 1: '/' lines, moving left going down; -1: '\\' lines"""
    E = energy(a, sign * scan, H); m = np.median(E); d = 1.4826 * np.median(np.abs(E - m)); i = int(E.argmax()); f = scan[i] + np.arange(-5, 6) * .002; e = energy(a, sign * f, H); q = np.polyfit(f - scan[i], e / e.max(), 2)
    return float(scan[i] - q[1] / 2 / q[0]) if q[0] < 0 else float(scan[i]), float((E[i] - m) / d)
def mask(r0, r1, c0=0, c1=512): m = np.zeros((512, 512)); m[r0:r1, c0:c1] = 1; return m
def ground(I, r):
    """BROTHER with every row slid by a random amount"""
    return np.stack([np.roll(I[i], r.integers(512), 0) for i in range(512)])
def plant(I, s, n, r, sign=1):
    """n segments of 20 to 100 rows, 1 pixel wide, lean s, lit with BROTHER's own lit colours, over the ground"""
    o = ground(I, r); L = I.reshape(-1, 3); L = L[L.sum(1) > 150]
    for _ in range(n): m = r.integers(20, 101); y = r.integers(-50, 512) + np.arange(m); x = np.floor(r.random() * 512 - sign * s * (y - 256)).astype(int) % 512; k = (y >= 0) & (y < 512); o[y[k], x[k]] = L[r.integers(len(L), size=k.sum())]
    return o
SQ = [(f"square row {a}, column {b}", mask(a, a + 128, b, b + 128)) for a in range(0, 512, 128) for b in range(0, 512, 128)]
if __name__ == "__main__":
    I = picture(); g = I.mean(2); A = prepare(g); ok = lambda s, c: c >= 8 and .9 <= s <= 1.1
    print("PICTURE", I.shape); line = lambda n, s, c, extra="": print(f"  {n:28} lean {s:7.4f}   contrast {c:7.1f}   {'read' if ok(s, c) else 'UNREADABLE'} {extra}")
    keep = {}
    for sg, nm in ((1, '"/" LINES'), (-1, '"\\" LINES')):
        print(nm); keep[sg] = lean(A, sign=sg); line("whole", *keep[sg])
        for n, m in (("upper half", mask(0, 256)), ("lower half", mask(256, 512))): line(n, *lean(A * m, sign=sg))
        for j, n in enumerate(("red", "green", "blue")): line(n, *lean(prepare(I[..., j]), sign=sg))
        for t in range(0, 512, 64): line(f"rows {t} to {t + 63}", *lean(A * mask(t, t + 64), sign=sg))
        for n, m in SQ: line(n, *lean(A * m, sign=sg))
        v = [lean(A * mask(int(np.ceil(8196 * i / 512)), min(512, 8196 * (i + 1) // 512)), 16, sign=sg) for i in range(32)]; print("  each video alone (lean, contrast):", " ".join(f"{i}:{s:.3f},{c:.0f}" for i, (s, c) in enumerate(v)))
        w = [s for s, c in v if ok(s, c)]; print(f"  videos read: {len(w)}, median {np.median(w) if w else np.nan:.4f}, spread {np.std(w) if w else np.nan:.4f}")
    print("UPRIGHT PARTS, scanned at -0.2 to 0.2"); print("  whole  lean %.4f contrast %.1f" % lean(A, scan=FLAT))
    print("ALL DIRECTIONS: contrast of the summed squares at leans -3 to 3 (positive: \"/\"), tops above 4")
    S = np.round(np.arange(-3, 3.001, .02), 2); E = energy(A, S); m = np.median(E); d = 1.4826 * np.median(np.abs(E - m)); z = (E - m) / d; print("  ", [(float(S[i]), round(float(z[i]), 1)) for i in range(1, len(S) - 1) if z[i] > 4 and z[i] >= z[i - 1] and z[i] >= z[i + 1]])
    r = np.random.default_rng(7); print("CONTROLS"); print("  ground alone, contrasts:", [round(lean(prepare(ground(I, r).mean(2)))[1], 1) for _ in range(6)])
    t = keep[1][1]; best = None
    for n in (30, 60, 100, 150, 200, 300, 400, 600, 800):
        c = np.mean([lean(prepare(plant(I, 1.0, n, r).mean(2)))[1] for _ in range(3)]); best = (n, c); print(f"  {n} segments: contrast {c:.1f}")
        if c >= t: break
    n = best[0]; print("  segments used:", n)
    for s in (.97, .99, 1., 1.01):
        W, U, Q = [], [], []
        for _ in range(20):
            p = prepare(plant(I, s, n, r).mean(2)); W.append(lean(p)[0]); U.append(lean(p * mask(0, 256))[0])
            for _, m in SQ[::5]:
                x, c = lean(p * m); Q.append(x) if ok(x, c) else None
        print(f"  planted {s:.3f}: whole {np.mean(W):.4f} +- {np.std(W):.4f} | upper half {np.mean(U):.4f} +- {np.std(U):.4f} | squares {np.mean(Q) if Q else np.nan:.4f} +- {np.std(Q) if Q else np.nan:.4f} ({len(Q)} of 80 read)", flush=True)
