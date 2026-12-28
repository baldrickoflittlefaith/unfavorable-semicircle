"""T1 to T3: repeated sharpening of pictures with almost no red.   nice PYTHON -B analysis/breadth-dither/lowred.py > analysis/breadth-dither/lowred.txt"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from stats import *; from flat import zones; from numba import njit; from scipy.ndimage import gaussian_filter as gf
rng = np.random.default_rng(10); sm = lambda s: (lambda v: (v - v.mean()) / v.std())(gf(rng.normal(size=(128, 1024)), s, mode="wrap"))
@njit
def once(a):
    """9 in the middle, -1 around, cut to 0 to 255; first and last column left alone, edge rows repeated"""
    h, w, _ = a.shape; o = a.copy()
    for y in range(h):
        u = max(y - 1, 0); d = min(y + 1, h - 1)
        for x in range(1, w - 1):
            for c in range(3):
                s = 9 * a[y, x, c] - (a[u, x - 1, c] + a[u, x, c] + a[u, x + 1, c] + a[y, x - 1, c] + a[y, x + 1, c] + a[d, x - 1, c] + a[d, x, c] + a[d, x + 1, c]); o[y, x, c] = 0 if s < 0 else 255 if s > 255 else s
    return o
def times(a, n):
    a = a.astype(np.int64)
    for _ in range(n): a = once(a)
    return a
def six(a, tol=.03): lo, hi = a.min(2), a.max(2); r = np.maximum(hi - lo, 1); T = (a - lo[..., None]) / r[..., None]; b = T > .5; bad = (np.abs(T - b) > tol).any(2); return np.where(hi == lo, 6, np.where(bad, -2, states(b.astype(int))))
def family():
    out = []
    for s in ((4, 16), (8, 40), (12, 50), (30, 120)):
        for A in (3, 10, 30):
            for r in range(4): m, k = rng.uniform(-.5, 2), rng.uniform(.3, 1.5); g, b = rng.uniform(90, 150), rng.uniform(160, 230); L = sm(s); out.append((f"{s}, red {m:.1f} +- {k:.1f}, green {g:.0f}, blue {b:.0f} +- {A}", np.clip(np.rint(np.stack([m + k * (.7 * L + .7 * sm(s)), g + A * L, b + A * (.7 * L + .7 * sm(s))], 2)), 0, 255)))
    return out
if __name__ == "__main__":
    REF = (p1(H0), p2(H0), p5(H0)); e0 = [agree(r[:-1], r[1:]) for r in H0]; print("BREADTH", np.round(REF[0], 2).tolist(), np.round(REF[1], 2).tolist(), np.round(REF[2], 2).tolist(), {k: round(v, 3) for k, v in list(zones(H0).items())[:5]}, "rows 0, 127, highest of 8 to 119:", np.round([e0[0], e0[127], max(e0[8:120])], 2).tolist()); F = family()
    for n in (6, 8, 10, 12, 16, 20, 30):
        c = np.zeros(4, int); t2 = t3 = six_ok = 0; best = (9,)
        for pn, a in F:
            S = six(times(a, n)); 
            if (S[:, 1:-1] == -2).mean() > .05: continue
            six_ok += 1; H = spoil(S, rng); a1, b, z = p1(H), p2(H), p5(H); d = max(abs(x - y) for x, y in zip(a1, REF[0])); m = [d < .08, all(.75 < x / y < 1.25 for x, y in zip(b, REF[1])), all(.5 < (x + 1e-9) / y < 2 for x, y in zip(z, REF[2]))]; c[:3] += m; g = max(p3(H).values()) if all(m) else 9; c[3] += all(m) and g < 5
            if m[0]: q = zones(H0 * 0 + np.where(H0 < 0, -1, S)); t2 += q.get("RGCB", 0) >= .05 and q.get("GCBn", 0) >= .05 and not any(v > .05 and len(k) <= 4 for k, v in q.items() if k not in ("RGCB", "GCBn")); e = [agree(r[:-1], r[1:]) for r in S]; t3 += min(e[0], e[127]) > max(e[8:120])
            score = d + (0 if all(m) and g < 5 else 1)
            if score < best[0]: q = zones(np.where(H0 < 0, -1, S)); best = (score, round(d, 3), np.round(a1, 2).tolist(), np.round(b, 2).tolist(), np.round(z, 2).tolist(), {k: round(v, 3) for k, v in list(q.items())[:4]}, pn)
        print(f"{n} passes: six hues {six_ok} of {len(F)}; meet P1, P2, P5, all of P1 to P5: {c.tolist()}; of those meeting P1: T2 {t2}, T3 {t3}; best", *best[1:], flush=True)
