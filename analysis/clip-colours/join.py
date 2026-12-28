"""python -B join.py WORK      G: the colours of POINT (saved clips), DEPTH and FMI joined in the order of the numbers. (a) equal pairs in groups of 2 to 20, (b) row length, (c) path."""
import sys, glob, numpy as np
from PIL import Image
W = sys.argv[1]; z = {}
def load(files, s):
    N, F, C = [], [], []
    for f in files:
        d = np.load(f); L = d["L"]; b = np.cumsum(L) - L; k = np.flatnonzero(d["S"] == s)
        if len(k): A = d["A"]; N += d["N"][k].tolist(); F += d["F"][k].tolist(); C += [A[b[i]:b[i] + L[i], :3].copy() for i in k]
    return np.array(N), F, C
def groups(x, tol, name):                                   # x: places x 3, NaN = not held
    out = []
    for p in range(2, 21):
        for i in range(p):
            for j in range(i + 1, p):
                v = []
                for s in range(p):
                    a = np.arange(s, len(x) - p, p); d = np.abs(x[a + i] - x[a + j]).max(1); d = d[~np.isnan(d)]; v.append((d <= tol).mean() if len(d) > 50 else 0)
                out.append((max(v), float(np.median(v)), p, int(np.argmax(v)), i + 1, j + 1))
    hit = [o for o in out if o[0] >= .9 and o[1] < .5]; out.sort(key=lambda o: o[1] - o[0]); print(f"{name} (a) {len(out)} pairs of places in groups of 2 to 20; at 90% at one start with the middle start under 50%: {len(hit)}")
    for o in (hit or out)[:6]: print("      group of %d from place %d: places %d and %d equal in %.1f%%, middle start %.1f%%" % (o[2], o[3], o[4], o[5], 100 * o[0], 100 * o[1]))
def rows(x, name, top=1500):
    y = x[:, 0] - np.nanmean(x[:, 0]); g = np.random.default_rng(3)
    def like(y): return np.array([(lambda a, b: np.corrcoef(a[(k := ~np.isnan(a + b))], b[k])[0, 1])(y[w:], y[:-w]) for w in range(2, top + 1)])
    r = like(y); pk = r[1:-1] - np.maximum(r[:-2], r[2:]); k = np.argsort(-pk)[:4]; best = [0.]
    for _ in range(200):
        s = y.copy(); h = ~np.isnan(s); s[h] = g.permutation(s[h]); best.append(np.nanmax(like(s)) if len(s) < 40000 else 0)
    print(f"{name} (b) likeness to the row above, widths 2 to {top}; standing out most over both neighbours:", ", ".join(f"{i + 3} ({r[i + 1]:.3f}, by {pk[i]:.3f})" for i in k), "; best of 200 shuffles %.3f" % max(best) if len(y) < 40000 else "; shuffles not run, list too long")
def path(x, name):
    g = np.random.default_rng(4); d = np.linalg.norm(np.diff(x, axis=0), axis=1); a, b = x[g.integers(0, len(x), 200000)], x[g.integers(0, len(x), 200000)]; print(f"{name} (c) step in order / random pair: {np.nanmedian(d) / np.nanmedian(np.linalg.norm(a - b, axis=1)):.3f}")
def rgb(a): y, u, v = 1.16438 * (a[..., 0] - 16), a[..., 1] - 128, a[..., 2] - 128; return np.stack([y + 1.59603 * v, y - .39176 * u - .81297 * v, y + 2.01723 * u], -1).clip(0, 255)
# POINT: a clip's 44 colours are its frames 1, 4, 7 ... (middle frame of three); its number is that of the nearest row of the community's picture
N, F, C = load(sorted(glob.glob(W + "/all0?.npz")), "POINT"); T = np.asarray(Image.open("sources/community-wiki/docs/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44].astype(float); T[T[:, 3] == 0] = np.nan; T = T[:, :3].reshape(5819, 44, 3)
V = np.array([rgb(c[1::3][:44]) for c in C if len(c) >= 131]); num, miss, nxt = [], [], []
for v in V: e = np.nan_to_num(np.abs(T - v).mean((1, 2)), nan=999); o = np.argsort(e)[:2]; num.append(o[0]); miss.append(e[o[0]]); nxt.append(e[o[1]])
num = np.array(num); print("POINT", len(V), "clips read, different numbers", len(set(num.tolist())), "from", num.min(), "to", num.max(), "; miss median %.2f, most %.2f; nearest other number median %.2f, least %.2f" % (np.median(miss), max(miss), np.median(nxt), min(nxt)), "; files in the order of their dates:", "numbers rise in %.1f%%" % (100 * (np.diff(num) > 0).mean()))
x = np.full((5819, 44, 3), np.nan); x[num] = V; x = x.reshape(-1, 3)
for s in range(6):
    a = np.arange(s, len(x) - 6, 6); d1, d2 = np.abs(x[a + 2] - x[a + 3]).max(1), np.abs(x[a] - x[a + 5]).max(1); k = ~np.isnan(d1 + d2); print("   groups of six from place", s, ": 3rd = 4th and 1st = 6th within 1.5 levels in %.1f%% of %d" % (100 * ((d1[k] <= 1.5) & (d2[k] <= 1.5)).mean(), k.sum()))
groups(x, 1.5, "POINT"); rows(x, "POINT"); path(x, "POINT")
# DEPTH: four colours a clip
N, F, C = load([W + "/depth.npz"], "DEPTH-long"); D = np.full((N.max() + 1, 4, 3), np.nan)
for n, c in zip(N, C): D[n] = [rgb(c[i:i + 3]).mean(0) for i in (6, 21, 36, 51)]
x = D.reshape(-1, 3); groups(x, 1.5, "DEPTH"); rows(x, "DEPTH"); path(x, "DEPTH")
N, F, C = load(sorted(glob.glob(W + "/all0?.npz")), "FMI"); o = np.argsort([{14: 15, 15: 14}.get(int(n), n) for n in N]); x = np.concatenate([rgb(np.delete(C[i], np.flatnonzero(np.abs(np.diff(C[i], axis=0)).max(1) < .02)[:0], axis=0)) for i in o])
d = np.abs(np.diff(x, axis=0)).max(1); h = [round(float((d[i::6] < 1).mean()), 2) for i in range(6)]; print("FMI frames", len(x), "share of equal neighbours by frame mod 6", h)
keep = np.concatenate([np.delete(rgb(C[i]), np.flatnonzero(np.arange(len(C[i])) % 6 == np.bincount((np.flatnonzero(np.abs(np.diff(C[i], axis=0)).max(1) < 1) + 1) % 6, minlength=6).argmax()), axis=0) for i in o]); print("   without them", len(keep)); groups(keep, 1.5, "FMI"); rows(keep, "FMI"); path(keep, "FMI")
