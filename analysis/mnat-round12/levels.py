"""BROTHER: how many exact colours has each square, and where in the picture do the few colours stand? python -B levels.py WORK ; marks: CHECKS.txt, test 3b."""
from brother import *
from scipy.ndimage import uniform_filter
C, Mi = Q["MP4"]["corner"], Q["MP4"]["middle"]; r = lambda I: np.round(I).astype(int)
def pick(I): v = r(I)[IN].ravel(); h = np.bincount(v[v > 20], minlength=256) / (v > 20).sum(); return [int(i) for i in np.where(h >= .015)[0]], h
def on(I, L, reg): v = r(I)[reg].ravel(); v = v[v > 20]; return float(np.isin(v, sorted({i + k for i in L for k in (-2, -1, 0, 1, 2)})).mean())
L, h = pick(C); LM, hm = pick(Mi); print("levels of the corner:", L, "| of the middle by the same rule:", LM)
for nm, hh in (("corner", h), ("middle", hm)): o = np.argsort(-hh)[:16]; print(f"   {nm}, commonest:", [(int(i), round(float(hh[i]), 3)) for i in sorted(o)])
OUT = (dist > 150) & (np.roll(dist, (256, 256), (0, 1)) > 150); COR = np.roll(IN, (256, 256), (0, 1))
for k in B:
    print(k, "share of lit values on the corner's levels: corner %.3f, middle %.3f, rest of the picture %.3f | on the middle's levels: corner %.3f, middle %.3f" % (on(B[k], L, COR), on(B[k], L, IN), on(B[k], L, OUT), on(B[k], LM, COR), on(B[k], LM, IN)), "| corner's levels moved by 10, 20, 30:", [round(on(B[k], [i + s for i in L], COR), 3) for s in (10, 20, 30)])
S = sorted({i + k for i in L for k in (-2, -1, 0, 1, 2)}); np.save(W + "/levels.npy", np.array(L))
for k in B:
    v = r(B[k]); li = (v > 20).sum(2).astype(float); hit = ((v > 20) & np.isin(v, S)).sum(2).astype(float); a, b = [uniform_filter(q, 24, mode="wrap") for q in (hit, li)]; sh = np.where(b > .15, a / np.maximum(b, 1e-9), np.nan); g = np.arange(0, 512, 8); inside = np.roll(dist, (256, 256), (0, 1)) <= 150 - 24; outside = np.roll(dist, (256, 256), (0, 1)) >= 151 + 24
    m = np.isfinite(sh); u = np.zeros_like(m); u[::8, ::8] = 1; x, y = sh[m & u & inside], sh[m & u & outside]; half = (np.median(x) + np.median(y)) / 2; print(f"{k}, map: windows inside the corner square {len(x)}, middle share {np.median(x):.3f}, above halfway {np.mean(x > half):.3f}; outside {len(y)}, {np.median(y):.3f}, below halfway {np.mean(y < half):.3f}"); np.save(f"{W}/map_{k}.npy", sh)
    d2 = np.roll(dist, (256, 256), (0, 1)); print("   by distance from the middle of the corner square:", [(int(t), round(float(hit[(d2 >= t) & (d2 < t + 5)].sum() / li[(d2 >= t) & (d2 < t + 5)].sum()), 2)) for t in range(125, 180, 5)])
# rival: corner = middle reduced to few levels
for k in B:
    c, m = r(Q[k]["corner"])[IN].ravel(), r(Q[k]["middle"])[IN].ravel(); print(k, "values of the middle where the corner has a level (10, 50, 90 of 100):", {n: [int(i) for i in np.percentile(m[(abs(c - n) <= 2)], (10, 50, 90))] for n in [0] + L if (abs(c - n) <= 2).sum() > 200})
    rg = np.random.default_rng(1); i, j = rg.integers(0, len(c), (2, 400000)); t = (c[i] - c[j] > 30); print("   pairs in the wrong order (middle darker by over 5 where the corner is brighter by over 30): %.3f of %d" % ((m[i][t] < m[j][t] - 5).mean(), t.sum()), "| corner lit where the middle is black (under 10): %.3f of the corner's lit values; middle lit where the corner is black: %.3f" % ((m[c > 40] < 10).mean(), (c[m > 40] < 10).mean()))
