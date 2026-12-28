"""Part 2 of CHECKS.txt: the possible causes a to f.   python -B analysis/neighbor-sounds/causes.py > analysis/neighbor-sounds/causes.txt"""
from collections import defaultdict

from scipy.stats import rankdata

from common import *

rng = np.random.default_rng(3)
raw = load(sizes=True)
data = ordered(raw)
D = [data[s] for s in SEASONS]
parts = [d["x"] for d in D]
real = U(parts)
say = lambda *t: print(*t, flush=True)


def null(make, n=2000):
    return np.array([U(make()) for _ in range(n)])


def line(name, r, c, two=False):
    say(f"  {name:62} {r:9.3f}  chance {c.mean():9.3f} spread {c.std():7.3f}  P {pval(r, c, two):.4f}")


def within(keys):
    """Shuffle of the sounds among videos with the same key, season by season"""
    groups = [[np.flatnonzero(k == v) for v in np.unique(k)] for k in keys]
    def make():
        out = []
        for x, gs in zip(parts, groups):
            y = x.copy()
            for i in gs:
                y[i] = x[rng.permutation(i)]
            out.append(y)
        return out
    return make


say(f"{sum((x < 0).sum() for x in parts)} of {sum(map(len, parts)):,} videos have no single sound")
say("a. ORDER")
offs = range(13)
orders = [[better(raw[s], k) for s in SEASONS] for k in offs]
at = lambda X, k: U([x[o] for x, o in zip(X, orders[k])])
X = [raw[s]["x"] for s in SEASONS]
r = np.array([at(X, k) for k in offs])
c = np.array([[at(Y, k) for k in offs] for Y in ([rng.permutation(x) for x in X] for _ in range(1500))])
say("  A1 U at 0 to 12 s:", " ".join(f"{v:.0f}" for v in r))
say("     P of each:     ", " ".join(f"{p:.3f}" for p in pval(r, c)))
line("A1 highest U of the 13 offsets", r.max(), c.max(1))
late = [d["file"] - d["listed"] for d in D]
cls = [np.floor(rankdata(v) / (len(v) + 1) * 20) for v in late]
line("A2 shuffled among videos of like lateness", real, null(within(cls)))
tied = []
for _ in range(200):
    tied.append(U([raw[s]["x"][better(raw[s], back(s), rng.random(len(raw[s]["x"])))] for s in SEASONS]))
n_tied = sum(int((np.diff(d["when"]) == 0).sum()) for d in D)
say(f"  A3 {n_tied} neighbors share the deciding second. Ties broken at random, 200 times: U {np.mean(tied):.0f}, from {min(tied):.0f} to {max(tied):.0f}; above 1,400 in {sum(v > 1400 for v in tied)} of 200")
for name, lo, hi in (("0 s", 0, 0), ("1 s", 1, 1)):
    sel = [np.flatnonzero((np.diff(d["when"]) >= lo) & (np.diff(d["when"]) <= hi)) for d in D]
    up = sum(((d["x"][i + 1] > d["x"][i]) & (d["x"][i + 1] < 36)).sum() for d, i in zip(D, sel)); dn = sum(((d["x"][i + 1] < d["x"][i]) & (d["x"][i] < 36)).sum() for d, i in zip(D, sel))
    tu = sum((d["title"][i + 1] > d["title"][i]).sum() for d, i in zip(D, sel)); td = sum((d["title"][i + 1] < d["title"][i]).sum() for d, i in zip(D, sel))
    say(f"  A4 neighbors {name} apart: second later in the alphabet {up} of {up + dn} ({(up - dn) / (up + dn) ** .5:+.1f} standard deviations from half); title higher {tu} of {tu + td} ({(tu - td) / (tu + td) ** .5:+.1f})")
sets = {"in all three orders": [], "in the better order only": [], "in the better order and one other": []}
for d in D:
    n = len(d["x"]); i = np.arange(n - 1); c0 = np.zeros(n - 1, int)
    for o in (np.lexsort((d["listed"], d["file"])), np.lexsort((d["file"], d["listed"]))):
        p = np.empty(n, int); p[o] = np.arange(n); c0 += p[1:] - p[:-1] == 1
    for key, v in zip(sets, (2, 0, 1)):
        sets[key].append(i[c0 == v])
for key, idx in sets.items():
    def f(P):
        g = np.zeros(1369)
        for x, i in zip(P, idx):
            i = i[(x[i] >= 0) & (x[i + 1] >= 0)]; g += np.bincount(x[i] * 37 + x[i + 1], minlength=1369)
        return uneven(g)
    n = sum(map(len, idx)); r0, c = f(parts), np.array([f([rng.permutation(x) for x in parts]) for _ in range(2000)])
    line(f"A5 U of the {n:,} pairs {key}", r0, c)
    say(f"     excess {r0 - c.mean():+.0f}; a property of the sounds predicts about {(real - 1296) * n / 28834:+.0f}")

say("b. UPLOADS")
def H(v, x):
    """between-sound variance of the mean ranks (Kruskal-Wallis form), v already ranked and centered"""
    s = np.bincount(x, v, 37); return (s ** 2 / np.maximum(np.bincount(x, minlength=37), 1)).sum() / v.var()
def by_sound(name, vals, xs):
    vals, xs = [q[x >= 0] for q, x in zip(vals, xs)], [x[x >= 0] for x in xs]
    v = np.concatenate([(rankdata(q) - (len(q) + 1) / 2) / len(q) for q in vals])
    r = H(v, np.concatenate(xs)); c = np.array([H(v, np.concatenate([rng.permutation(x) for x in xs])) for _ in range(2000)]); line(name, r, c)
by_sound("size of the file by its sound", [d["size"] for d in D], parts)
for name, order, key in (("file time", lambda d: np.lexsort((d["listed"], d["file"])), "file"), ("listed time", lambda d: np.lexsort((d["file"], d["listed"])), "listed"), ("better order", lambda d: np.arange(len(d["x"])), "when")):
    o = [order(d) for d in D]; gap = [np.diff(d[key][i]) for d, i in zip(D, o)]
    by_sound(f"gap to the next video by this sound, {name}", gap, [d["x"][i][:-1] for d, i in zip(D, o)])
    by_sound(f"gap to the next video by the next sound, {name}", gap, [d["x"][i][1:] for d, i in zip(D, o)])
by_sound("lateness (file less listed time) by sound", late, parts)
sz = [(rankdata(d["size"]) - (len(d["x"]) + 1) / 2) / len(d["x"]) for d in D]
f = lambda q: sum((v[1:] * v[:-1]).sum() for v in q) / sum((v ** 2).sum() for v in q)
line("rank correlation of size with the size of the next video", f(sz), np.array([f([rng.permutation(v) for v in sz]) for _ in range(2000)]), True)

say("c. REPEATS")
keep = []
for d in D:
    k = np.ones(len(d["x"]), bool); seen = set()
    for i in range(len(k)):
        if d["title"][i] in seen: k[i] = 0
        seen.add(d["title"][i])
        w = slice(max(0, i - 20), i)
        if ((d["color"][w] == d["color"][i]).all(1) & (d["x"][w] == d["x"][i])).any(): k[i] = 0
    keep.append(k)
q = [x[k] for x, k in zip(parts, keep)]
line(f"U without {sum((~k).sum() for k in keep)} later videos of the same title, or color and sound", U(q), np.array([U([rng.permutation(x) for x in q]) for _ in range(2000)]))

say("d. READING")
m = defaultdict(set)
for d in D + [data["17"]]:
    for h, x in zip(d["md5"], d["x"]): m[h].add(int(x))
say(f"  soundtracks {len(m)}, with more than one character {sum(len(v) > 1 for v in m.values())}")
groups = ["BCEGUVZ", "H8", "NM", "PT", "Q23"]
def joined(gs):
    t = np.arange(37)
    for g in gs: t[list(g)] = g[0]
    return np.append(t, -1)                                # an unread sound (-1) stays unread
def zU(t):
    r = U([t[x] for x in parts]); c = np.array([U([t[rng.permutation(x)] for x in parts]) for _ in range(300)]); return r, c
r, c = zU(joined([[SIGNS.index(s) for s in g] for g in groups])); line("U with the easily confused joined", r, c); z0 = (r - c.mean()) / c.std()
zs = []
for _ in range(60):
    p = rng.permutation(36); g = []; i = 0
    for n in map(len, groups): g.append(p[i:i + n]); i += n
    r, c = zU(joined(g)); zs.append((r - c.mean()) / c.std())
say(f"     in standard deviations {z0:+.2f}; 60 random groupings of the same sizes {np.mean(zs):+.2f}, spread {np.std(zs):.2f}; as low {np.mean(np.array(zs) <= z0):.0%}; not joined {(real - 1296) / 51.8:+.2f}")

say("e. UNEQUAL USE")
line("U, shuffled within the season", real, null(lambda: [rng.permutation(x) for x in parts], 5000))
for w in (200, 50):
    line(f"U, shuffled within stretches of {w}", real, null(within([np.arange(len(x)) // w for x in parts]), 5000))
    def use(P):
        t = 0
        for x in P:
            n = len(x) // w; k = np.bincount((np.arange(n * w) // w) * 38 + x[:n * w] % 38, minlength=n * 38).reshape(n, 38)[:, :37]; e = k.sum(0) / max(n, 1); t += ((k - e) ** 2 / np.maximum(e, 1e-9)).sum()
        return t
    line(f"unevenness of use between stretches of {w}", use(parts), np.array([use([rng.permutation(x) for x in parts]) for _ in range(1000)]))

say("f. DEPENDENCE")
v = [U(parts, k) for k in range(1, 11)]
C = np.array([[U(Y, k) for k in range(1, 11)] for Y in ([rng.permutation(x) for x in parts] for _ in range(2000))])
say("  U at distances 1 to 10:", " ".join(f"{q:.0f}" for q in v)); say("  P:                     ", " ".join(f"{p:.3f}" for p in pval(np.array(v), C)))
line("distances 2 to 10 together", sum(v[1:]), C[:, 1:].sum(1))
T = np.arange(1369).reshape(37, 37).T.ravel(); off = a_ != b_
def sym(P):
    g = grids(P); z = cells(g, expect(g)); return np.corrcoef(z[off], z[T][off])[0, 1]
line("correlation of z(a,b) with z(b,a)", sym(parts), np.array([sym([rng.permutation(x) for x in parts]) for _ in range(2000)]), True)
def moved(P):
    g = grids(P); return abs(g.sum(0) - expect(g).sum(0)).sum() / 2 / g.sum()
r, c = moved(parts), np.array([moved([rng.permutation(x) for x in parts]) for _ in range(2000)])
line("share of pairs in the wrong cell, percent", r * 100, c * 100)
w2 = (real - 1296.2) / 28834
say(f"  size without luck: excess {real - 1296.2:.0f} on 28,834 pairs, w = {w2 ** .5:.3f}: a cell is typically {w2 ** .5:.1%} above or below its expected count; about one pair in {1 / (w2 ** .5 * .7979 / 2):.0f} would lie in another cell")
