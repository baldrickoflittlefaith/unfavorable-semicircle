"""Second round: is DELOCK in UPRIGHT at any size from 0.40 to 0.70? See the end of CHECKS.txt. Run after upright.py:
python3 -I analysis/families/lock-links/upright2.py"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
Z = np.load(HERE + "/work/upright.npz"); A, D = Z["A"], Z["D"]; N = range(40, 71)
fit = lambda a, n: np.asarray(Image.fromarray(a.astype(np.float32)).resize((n, n), Image.BOX if a.shape[0] == 2 * n else Image.ANTIALIAS if hasattr(Image, "ANTIALIAS") else Image.LANCZOS), float)


def places(a, n):
    """Likeness of UPRIGHT to a repeating n x n copy of a, for all n x n starts. Entry (r, c): UPRIGHT's top left corner lies on row r, column c of the tile."""
    b = fit(a, n); big = np.tile(b, (3, 3))[:n + 49, :n + 49]; s = (n + 99, n + 99); t = A - A.mean(); f = lambda q: np.fft.rfft2(q, s); one = np.ones_like(t)
    g = lambda q, k: np.fft.irfft2(f(q) * np.conj(f(k)), s)[:n, :n]
    v = g(big ** 2, one) - g(big, one) ** 2 / 2500; return g(big, t) / np.sqrt(np.maximum(v, 1e-6) * (t ** 2).sum())


def best(a):
    r = (-9,)
    for n in N: m = places(a, n); i = np.unravel_index(m.argmax(), m.shape); r = max(r, (float(m[i]), n, int(i[0]), int(i[1])))
    return r
R = {q: best(f(D)) for q, f in ways.items()}; print("A. DELOCK in UPRIGHT, any size (tile, row, column of UPRIGHT's corner)")
for q, v in R.items(): print(f"   {q}: {v[0]:.3f}, tile {v[1]}, row {v[2]}, column {v[3]}")
s0, n, r, c = R["turned 0"]; m = places(D, n); w = lambda v: (v + n // 2) % n - n // 2; yy, xx = np.mgrid[:n, :n]; far = np.maximum(abs(w(yy - r)), abs(w(xx - c))) > 2
print(f"   same size, over 2 pixels away: highest {m[far].max():.3f}, spread {m[far].std():.3f}; best at each size: " + " ".join(f"{k}:{places(D, k).max():.2f}" for k in range(n - 6, n + 7)))
o = sorted(((max(best(f(p))[0] for f in ways.values()), q) for q, p in other_pictures(100).items()), reverse=True)
print(f"B. {len(o)} other pictures, same search; top ones:", "; ".join(f"{q} {v:.3f}" for v, q in o[:8]), f"\n   DELOCK is {s0 / o[0][0]:.2f} times the best")
E = [(0, 37, 0, 1), (5, 43, 0, 1), (11, 57, 0, 1), (17, 40, 0, 1), (66, 78, 0, -1), (75, 61, 0, -1), (86, 81, 0, -1), (92, 78, 0, -1), (56, 1, -1, 0), (79, 16, -1, 0), (42, 24, -1, 0), (50, 82, 1, 0), (7, 97, -1, 0), (15, 97, 1, 0)]
z = n / 100


def at(y, x, r, c):
    """UPRIGHT's value where DELOCK's point (y, x) lands, or nan if it is outside the frame."""
    i, j = (int(np.floor((y + .5) * z)) - r) % n, (int(np.floor((x + .5) * z)) - c) % n; return A[i, j] if i < 50 and j < 50 else np.nan


def ends(r, c): return np.array([at(y - 3 * dy, x - 3 * dx, r, c) - at(y + 4 * dy, x + 4 * dx, r, c) for y, x, dy, dx in E])
e = ends(r, c); al = np.array([[(ends(i, j) > 0).sum() for j in range(n)] for i in range(n)])
print(f"C. loose ends right: {(e > 0).sum()} of {np.isfinite(e).sum()} in the frame ({np.round(e).tolist()}); best start over 2 pixels away {al[far].max()}, usual {np.median(al):.0f}")
# D. still picture
pk = frames(find("*DELOCK*")).max(0) > 100; by, bx = np.where(pk); Y, X = np.mgrid[:100, :100]; dist = np.sqrt(np.stack([(Y - q) ** 2 + (X - k) ** 2 for q, k in zip(by, bx)]).min(0))
I, J = np.mgrid[:50, :50]; ty, tx = (((I + r) % n) + .5) / z - .5, (((J + c) % n) + .5) / z - .5; iy, ix = ty.round().astype(int) % 100, tx.round().astype(int) % 100
dd = dist[iy, ix]; safe = dd >= 4; T = np.tile(fit(D, n), (3, 3)); d2 = np.tile(np.asarray(Image.fromarray(dist.astype(np.float32)).resize((n, n), Image.NEAREST), float), (3, 3)); k0 = dd.round()


def level(a, k): a = a.copy(); [a.__setitem__(k == q, a[k == q] - a[k == q].mean()) for q in np.unique(k)]; return a
ref = np.tile(level(fit(D, n), np.where(d2[:n, :n] >= 4, d2[:n, :n].round(), -1)), (3, 3)); q0 = level(A, np.where(safe, k0, -1)); res = np.full((n, n), np.nan)
for i in range(n):
    for j in range(n):
        s = (slice((r + i) % n, (r + i) % n + 50), slice((c + j) % n, (c + j) % n + 50)); k = safe & (d2[s] >= 4)
        if k.sum() >= 60: res[i, j] = np.corrcoef(ref[s][k], q0[k])[0, 1]
f2 = np.maximum(abs(w(yy)), abs(w(xx))) > 2; print(f"D. still picture, {safe.sum()} UPRIGHT pixels: in place {res[0, 0]:.3f}, best within 2 pixels {np.nanmax(res[~f2]):.3f}; {np.isfinite(res[f2]).sum()} slides: spread {np.nanstd(res[f2]):.3f}, highest {np.nanmax(res[f2]):.3f}")
# E. each part of UPRIGHT between tile edges, on its own
tile = np.tile(fit(D, n), (3, 3))[r:r + 50, c:c + 50]; ry, rx = (n - r) % n, (n - c) % n
for a, b in ((0, ry), (ry, 50)):
    for u, v in ((0, rx), (rx, 50)):
        if a < b <= 50 and u < v <= 50 and (b - a) * (v - u) >= 200: print(f"E. UPRIGHT rows {a}-{b - 1}, columns {u}-{v - 1} on DELOCK rows {((r + a) % n) / z:.0f}-{((r + b - 1) % n + 1) / z:.0f}, columns {((c + u) % n) / z:.0f}-{((c + v - 1) % n + 1) / z:.0f}: likeness {np.corrcoef(A[a:b, u:v].ravel(), tile[a:b, u:v].ravel())[0, 1]:.3f}")
np.savez(HERE + "/work/upright2.npz", n=n, r=r, c=c, tile=tile)
