"""L4 of CHECKS.txt.   python -B analysis/neighbor-sounds/extra.py > analysis/neighbor-sounds/extra.txt"""
from scipy.stats import rankdata

from common import *

rng = np.random.default_rng(6)
data = ordered(load())
D = [data[s] for s in SEASONS]
parts, when = [np.where(d["x"] < 0, 36, d["x"]) for d in D], [d["when"] for d in D]


def H(gap, x):
    s = np.bincount(x, gap, 37); return (s ** 2 / np.maximum(np.bincount(x, minlength=37), 1)).sum() / gap.var()


g, nx = [], []
for x, w in zip(parts, when):
    k = x[1:] < 36; v = rankdata(np.diff(w)[k]); g.append((v - v.mean()) / len(v)); nx.append(x[1:][k])
r = H(np.concatenate(g), np.concatenate(nx)); c = np.array([H(np.concatenate(g), np.concatenate([rng.permutation(x) for x in nx])) for _ in range(5000)])
print(f"(i) gap before by sound, 36 characters: {r:.1f}, chance {c.mean():.1f} spread {c.std():.1f}, P {pval(r, c):.4f}")

SPAN = np.r_[LENGTH[:36], 2.4]; SPAN = (SPAN - SPAN.mean()) / SPAN.std()


def late(s, star=None):
    out, W = [], []
    for x, w in zip([rng.permutation(x) for x in parts], when):
        t = w + s * SPAN[x] + (0 if star is None else star * (x == 36)); o = np.argsort(t, kind="stable"); out.append(x[o]); W.append(t[o])
    return out, W


cut = lambda v, n: np.floor((rankdata(v) - .5) / len(v) * n).astype(int)
a, b = [], []
for _ in range(20):
    P, W = late(4.57); a.append(U(P)); u = []
    ks = []
    for w in W:
        q = np.diff(w); k = cut(np.r_[np.median(q), q], 6) * 10 + cut(np.r_[q, np.median(q)], 6); ks.append([np.flatnonzero(k == v) for v in np.unique(k)])
    for _ in range(20):
        Y = [x.copy() for x in P]
        for y, x, gs in zip(Y, P, ks):
            for i in gs: y[i] = x[rng.permutation(i)]
        u.append(U(Y))
    b.append(np.mean(u))
print(f"(ii) late clocks at the size seen: U {np.mean(a):.0f}; after the shuffle of L2 {np.mean(b):.0f} (1,296 if nothing were kept)")
for s, star in ((.5, None), (.5, 37)):
    v = [U(late(s, star)[0]) for _ in range(200)]
    print(f"(iii) clocks late by {s} s for each standard deviation of length{'' if star is None else f', {star} s for *'}: U {np.mean(v):.0f} spread {np.std(v):.0f}")


def chain(c, n):
    r = rng.random(n); y = [int(rng.integers(37))]
    for q in r[1:]: y.append(min(36, int(np.searchsorted(c[y[-1]], q))))
    return np.array(y)


hit, val = [], []
for _ in range(100):
    p = np.exp(.0735 * rng.normal(size=(37, 37))); c = np.cumsum(p / p.sum(1, keepdims=True), 1)
    q = grids([chain(c, len(x)) for x in parts]); o = grids([chain(c, 29046)])
    v = np.corrcoef(cells(q, expect(q)), cells(o, expect(o)))[0, 1]; hit.append((v > .028 * 1.645, uneven(o) > 1296 + 1.645 * 51)); val.append(v)
print(f"(iv) BRILL with the same table of preferences: correlation {np.mean(val):.3f} spread {np.std(val):.3f} (found +0.014); found by the correlation in {np.mean([h[0] for h in hit]):.0%}, by its own U in {np.mean([h[1] for h in hit]):.0%}; as low as the real one in {np.mean(np.array(val) <= .014):.0%}")
hit = []
for _ in range(300):
    p = np.exp(.0735 * rng.normal(size=(37, 37))); p = p[26:36, 26:36]; c = np.cumsum(p / p.sum(1, keepdims=True), 1)
    y = [0]
    for q in rng.random(5366): y.append(min(9, int(np.searchsorted(c[y[-1]], q))))
    hit.append(uneven(grids([np.array(y) + 26]).sum(0)) > 81 + 1.645 * 12.7)
print(f"     season 17, by its own U: found in {np.mean(hit):.0%}")
