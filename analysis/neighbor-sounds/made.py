"""Part 3 of CHECKS.txt: series made with each cause, at the unevenness seen.   python -B analysis/neighbor-sounds/made.py > analysis/neighbor-sounds/made.txt"""
from scipy.stats import rankdata

from common import *

rng = np.random.default_rng(5)
data = ordered(load())
D = [data[s] for s in SEASONS]
parts = [np.where(d["x"] < 0, 36, d["x"]) for d in D]
when = [d["when"] for d in D]
ia, ib = [SEASONS.index(s) for s in A], [SEASONS.index(s) for s in B]
off, T = a_ != b_, np.arange(1369).reshape(37, 37).T.ravel()
JOIN = np.arange(37)
for g in ("BCEGUVZ", "H8", "NM", "PT", "Q23"):
    for q in g: JOIN[SIGNS.index(q)] = SIGNS.index(g[0])
mix = lambda: [rng.permutation(x) for x in parts]


def tests(P, W):
    """P sounds, W times, in the order in which they are found"""
    g = grids(P); e = expect(g); d = g - e; z = cells(g, e)
    v = [U(P, k) for k in range(1, 11)]
    near = [(x[:-1][np.diff(w) <= 2], x[1:][np.diff(w) <= 2]) for x, w in zip(P, W)]
    up = sum((b > a).sum() for a, b in near); dn = sum((b < a).sum() for a, b in near)
    r = np.concatenate([(rankdata(np.diff(w)) - len(w) / 2) / len(w) for w in W]); nx = np.concatenate([x[1:] for x in P]); s = np.bincount(nx, r, 37)
    use = 0
    for x in P:
        n = len(x) // 50; k = np.bincount(np.arange(n * 50) // 50 * 37 + x[:n * 50], minlength=n * 37).reshape(n, 37); q = k.sum(0) / n; use += ((k - q) ** 2 / np.maximum(q, 1e-9)).sum()
    return np.array([v[0], np.corrcoef(cells(g[ia], e[ia]), cells(g[ib], e[ib]))[0, 1], ((d.sum(0) ** 2 - (d ** 2).sum(0)) / np.maximum(e.sum(0), 1e-9)).sum(), v[0] - max(v[1:]),
                     (up - dn) / max(1, up + dn) ** .5, (s ** 2 / np.maximum(np.bincount(nx, minlength=37), 1)).sum() / r.var(), d.sum(0)[a_ == b_].sum(), -(uneven(grids([JOIN[x] for x in P]).sum(0)) - 629) / 35.7, use, np.corrcoef(z[off], z[T][off])[0, 1]])


NAMES = ["U", "R1", "R3", "distance 1 first", "near ties in order", "gap before, by sound", "same sound", "joined falls", "use by stretch", "a-b as b-a"]


def dependence(s):
    p = np.exp(s * rng.normal(size=(37, 37))); c = np.cumsum(p / p.sum(1, keepdims=True), 1); out = []
    for x in parts:
        r = rng.random(len(x)); y = [int(x[0])]
        for q in r[1:]: y.append(min(36, int(np.searchsorted(c[y[-1]], q))))
        out.append(np.array(y))
    return out, when


def ties(s):
    """neighbors up to 3 s apart are put in the order of their sounds, a share s of them"""
    out = mix()
    for x, w in zip(out, when):
        for i in np.flatnonzero((np.diff(w) <= 3) & (rng.random(len(w) - 1) < s)):
            if x[i] > x[i + 1]: x[i], x[i + 1] = x[i + 1], x[i]
    return out, when


SPAN = np.r_[LENGTH[:36], 2.4]; SPAN = (SPAN - SPAN.mean()) / SPAN.std()


def late(s):
    """both clocks run late by s seconds for each standard deviation of the length of the sound"""
    out, W = [], []
    for x, w in zip(mix(), when):
        t = w + s * SPAN[x]; o = np.argsort(t, kind="stable"); out.append(x[o]); W.append(t[o])
    return out, W


def repeats(s):
    out = mix()
    for x in out:
        for i in np.flatnonzero(rng.random(len(x) - 1) < s): x[i + 1] = x[i]
    return out, when


PARTNER = np.arange(37)
for p in ("BE", "CZ", "GU", "H8", "NM", "PT", "Q2"): i, j = map(SIGNS.index, p); PARTNER[i], PARTNER[j] = j, i


def confusion(s):
    """after a sound of the first half of the reading, the first of two alike sounds is taken for the second"""
    out = mix()
    for x in out:
        y = x.copy(); i = np.flatnonzero((y[:-1] < 18) & (PARTNER[y[1:]] > y[1:]) & (rng.random(len(y) - 1) < s)) + 1; x[i] = PARTNER[y[i]]
    return out, when


def drift(s):
    out = []
    for x in parts:
        n = len(x) // 50 + 1; p = np.exp(s * rng.normal(size=(n, 37))); c = np.cumsum(p / p.sum(1, keepdims=True), 1); k = np.arange(len(x)) // 50
        out.append(np.minimum((rng.random(len(x))[:, None] > c[k]).sum(1), 36))
    return out, when


chance = np.array([tests(mix(), when) for _ in range(2000)])
lim, clear = np.quantile(chance, .95, 0), np.quantile(chance, .9995, 0)
lim[7] = clear[7] = -.71
two = np.quantile(abs(chance[:, 9]), .95)
real = tests(parts, when)
print("Threshold (1 in 20 by chance):", "; ".join(f"{n} {v:.3g}" for n, v in zip(NAMES, lim)))
print("Real series:                  ", "; ".join(f"{n} {v:.3g}" for n, v in zip(NAMES, real)), flush=True)
print("Share of made series above the threshold (1 in 20)")
for name, f, lo, hi in (("true dependence", dependence, 0, .3), ("near ties in order of sound", ties, 0, 1), ("clocks late by length", late, 0, 30), ("repeats", repeats, 0, .1), ("confusion after a neighbor", confusion, 0, 1), ("drifting use", drift, 0, 1.5)):
    top = np.mean([U(f(hi)[0]) for _ in range(8)])
    if top > 1451:
        for _ in range(8):
            mid = (lo + hi) / 2
            if np.mean([U(f(mid)[0]) for _ in range(12)]) > 1451: hi = mid
            else: lo = mid
    c = np.array([tests(*f(hi)) for _ in range(120)]); hit = c > lim; hit[:, 9] = abs(c[:, 9]) > two
    k = abs(c[:, 0] - 1451) < 40
    print(f"  {name:28} strength {hi:.3f}, mean U {c[:, 0].mean():.0f}: " + "; ".join(f"{n} {v:.0%}" for n, v in zip(NAMES, hit.mean(0))) + f"; R1 or R3 {(hit[:, 1] | hit[:, 2]).mean():.0%}; mean R1 {c[:, 1].mean():.3f}", flush=True)
