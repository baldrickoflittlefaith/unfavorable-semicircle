"""Third round: DELOCK in UPRIGHT, sizes 0.30 to 0.70 in fine steps. See the end of CHECKS.txt. Run after upright.py:
python3 -I analysis/families/lock-links/upright3.py"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
Z = np.load(HERE + "/work/upright.npz"); A, D = Z["A"], Z["D"]; t = A - A.mean(); T2 = (t ** 2).sum(); F, G = np.fft.rfft2, lambda q: np.fft.irfft2(q, (100, 100))


def weights(s):
    """50 x 100: how much of each DELOCK row (repeating) each UPRIGHT row covers, when UPRIGHT starts at row 0."""
    W = np.zeros((50, 100)); e = np.arange(51) / s
    for i in range(50):
        for k in range(int(e[i]), int(np.ceil(e[i + 1]))): W[i, k % 100] += (min(k + 1, e[i + 1]) - max(k, e[i])) * s
    return W
WS = {}


def places(a, s):
    """Likeness of UPRIGHT to repeating a at size s, for all 100 x 100 starts."""
    if s not in WS:
        W = weights(s); L = np.zeros((50, 100)); e = np.arange(50) / s
        for i, x in enumerate(e): k = int(x); q = x - k; L[i, k % 100] += 1 - q; L[i, (k + 1) % 100] += q
        w = 1 / s; box = np.zeros(100); [box.__setitem__(k, min(k + 1, w) - k) for k in range(int(np.ceil(w)))]; box /= w
        WS[s] = F(W.T @ t @ W), F(np.outer(L.sum(0), L.sum(0))), F(np.outer(box, box))
    n, l, b = WS[s]; fa = F(a); B = G(fa * np.conj(b)); num = G(fa * np.conj(n)); m = G(F(B) * np.conj(l)); v = G(F(B * B) * np.conj(l)) - m ** 2 / 2500
    return num / np.sqrt(np.maximum(v, 1e-6) * T2)


def exact(a, s, r, c): W = weights(s); return W @ np.roll(a, (-r, -c), (0, 1)) @ W.T
S = np.round(np.arange(.30, .7001, .005), 3)


def best(a, S=S):
    r = (-9,)
    for s in S: m = places(a, float(s)); i = np.unravel_index(m.argmax(), m.shape); r = max(r, (float(m[i]), float(s), int(i[0]), int(i[1])))
    return r
if __name__ == "__main__":
    print("A. size, then DELOCK's row and column under UPRIGHT's top left corner")
    for q, f in ways.items():
        v = best(f(D)); print(f"   {q}: {v[0]:.3f}, size {v[1]:.3f}, row {v[2]}, column {v[3]}")
        if q == "turned 0": R = best(D, np.round(np.arange(v[1] - .006, v[1] + .0061, .001), 4))
    s0, s, r, c = R; P = exact(D, s, r, c); s0 = np.corrcoef(P.ravel(), A.ravel())[0, 1]; m = places(D, s); w = lambda v: (v + 50) % 100 - 50; yy, xx = np.mgrid[:100, :100]; far = np.maximum(abs(w(yy - r)), abs(w(xx - c))) > 2 / s
    print(f"   refined: {s0:.3f}, size {s:.3f} (one UPRIGHT pixel = {1 / s:.2f} DELOCK pixels), row {r}, column {c}; highest slide over 2 UPRIGHT pixels away {m[far].max():.3f}, spread {m[far].std():.3f}")
    o = sorted(((max(best(f(p))[0] for f in ways.values()), q) for q, p in other_pictures(100).items()), reverse=True)
    print(f"B. {len(o)} other pictures, same search; top ones:", "; ".join(f"{q} {v:.3f}" for v, q in o[:8]), f"\n   DELOCK is {s0 / o[0][0]:.2f} times the best")
    E = [(0, 37, 0, 1), (5, 43, 0, 1), (11, 57, 0, 1), (17, 40, 0, 1), (66, 78, 0, -1), (75, 61, 0, -1), (86, 81, 0, -1), (92, 78, 0, -1), (56, 1, -1, 0), (79, 16, -1, 0), (42, 24, -1, 0), (50, 82, 1, 0), (7, 97, -1, 0), (15, 97, 1, 0)]

    def at(y, x, r, c): i, j = int(((y + .5 - r) % 100) * s), int(((x + .5 - c) % 100) * s); return A[i, j] if i < 50 and j < 50 else np.nan

    def ends(r, c): return np.array([at(y - 3 * dy, x - 3 * dx, r, c) - at(y + 4 * dy, x + 4 * dx, r, c) for y, x, dy, dx in E])
    e = ends(r, c); al = np.array([[(ends(i, j) > 0).sum() for j in range(100)] for i in range(100)])
    print(f"C. loose ends right: {(e > 0).sum()} of {np.isfinite(e).sum()} ({np.round(e).tolist()}); best start over 2 pixels away {al[far].max()}, usual {np.median(al):.0f}; starts as good: {(al[far] >= (e > 0).sum()).sum()} of {far.sum()}")
    pk = frames(find("*DELOCK*")).max(0) > 100; by, bx = np.where(pk); Y, X = np.mgrid[:100, :100]; dist = np.sqrt(np.stack([(Y - q) ** 2 + (X - k) ** 2 for q, k in zip(by, bx)]).min(0))
    iy, ix = [np.floor((o + (np.arange(50) + .5) / s) % 100).astype(int) for o in (r, c)]; dd = dist[np.ix_(iy, ix)]; safe = dd >= 4

    def level(a, k): a = a.copy(); [a.__setitem__(k == q, a[k == q] - a[k == q].mean()) for q in np.unique(k)]; return a
    q0 = level(A, np.where(safe, dd.round(), -1)); base = level(D, np.where(dist >= 4, dist.round(), -1)); base[dist < 4] = 0; ok = (dist >= 4).astype(float); res = np.full((100, 100), np.nan); W = weights(s)
    for i in range(100):
        for j in range(100):
            k = safe & (W @ np.roll(ok, (-r - i, -c - j), (0, 1)) @ W.T > .95)
            if k.sum() >= 60: res[i, j] = np.corrcoef(exact(base, s, r + i, c + j)[k], q0[k])[0, 1]
    f2 = np.maximum(abs(w(yy)), abs(w(xx))) > 2 / s; print(f"D. still picture, {safe.sum()} UPRIGHT pixels: in place {res[0, 0]:.3f}; {np.isfinite(res[f2]).sum()} slides: spread {np.nanstd(res[f2]):.3f}, highest {np.nanmax(res[f2]):.3f}")
    ry, rx = (100 - r) * s, (100 - c) * s; ey = [0] + [int(np.ceil(ry + k * 100 * s)) for k in range(2) if ry + k * 100 * s < 50] + [50]; ex = [0] + [int(np.ceil(rx + k * 100 * s)) for k in range(2) if rx + k * 100 * s < 50] + [50]
    for a, b in zip(ey, ey[1:]):
        for u, v in zip(ex, ex[1:]):
            if (b - a) * (v - u) >= 200: print(f"E. UPRIGHT rows {a}-{b - 1}, columns {u}-{v - 1} on DELOCK rows {(r + a / s) % 100:.0f}-{(r + b / s - .01) % 100:.0f}, columns {(c + u / s) % 100:.0f}-{(c + v / s - .01) % 100:.0f}: likeness {np.corrcoef(A[a:b, u:v].ravel(), P[a:b, u:v].ravel())[0, 1]:.3f}")
    np.savez(HERE + "/work/upright3.npz", s=s, r=r, c=c, P=P)
