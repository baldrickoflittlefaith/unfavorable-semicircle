"""Part 1 of CHECKS.txt: halves, groups of pairs, season 17 and BRILL.   python -B analysis/neighbor-sounds/halves.py > analysis/neighbor-sounds/halves.txt"""
import csv

from common import *

rng = np.random.default_rng(1)
data = ordered(load())
parts = [data[s]["x"] for s in SEASONS]
ia, ib = [SEASONS.index(s) for s in A], [SEASONS.index(s) for s in B]


def measures(g):
    e = expect(g)
    za, zb = cells(g[ia], e[ia]), cells(g[ib], e[ib])
    d = g - e
    tot = e.sum(0)
    r3 = ((d.sum(0) ** 2 - (d ** 2).sum(0)) / np.maximum(tot, 1e-9)).sum()
    r2 = (zb[np.argsort(-za, kind="stable")[:30]].mean() + za[np.argsort(-zb, kind="stable")[:30]].mean()) / 2
    grp = lambda i: GMASK @ (g[i].sum(0) - e[i].sum(0))
    alls = np.arange(len(g))
    return np.concatenate([[uneven(g.sum(0)), uneven(g[ia].sum(0)), uneven(g[ib].sum(0)), np.corrcoef(za, zb)[0, 1], r2, ((za >= 2) & (zb >= 2)).sum(), r3], grp(alls), grp(ia), grp(ib)]), za, zb


g = grids(parts)
real, za, zb = measures(g)
N = 5000
copies = np.array([measures(grids([rng.permutation(x) for x in parts]))[0] for _ in range(N)])
print(f"Videos in half A {sum(len(data[s]['x']) for s in A):,}, in half B {sum(len(data[s]['x']) for s in B):,}. Pairs {g.sum():,.0f}. {N:,} shuffles within the seasons")
for i, n in enumerate(["U, ten seasons", "U, half A", "U, half B", "R1 correlation of A and B", "R2 mean z of the other half's 30 highest", "cells with z of 2 in both", "R3 agreement of all seasons"]):
    print(f"  {n:42} {real[i]:9.3f}  chance {copies[:, i].mean():9.3f} spread {copies[:, i].std():7.3f}  P {pval(real[i], copies[:, i]):.4f}")
print("  cells with z of 2 or more in both halves:", " ".join(SIGNS[i // 37] + SIGNS[i % 37] for i in np.flatnonzero((za >= 2) & (zb >= 2))))
print("Groups of pairs: count above expected (P two-sided) in all, half A, half B")
e = expect(g)
for i, n in enumerate(GROUPS):
    v = [(real[7 + i + 8 * k], pval(real[7 + i + 8 * k], copies[:, 7 + i + 8 * k], True)) for k in range(3)]
    print(f"  {n:22} expected {GMASK[i] @ e.sum(0):7.0f}: " + "; ".join(f"{a:+6.0f} (P {p:.3f})" for a, p in v))

print("R4. Season 17 and BRILL")
x17 = data["17"]["x"]
b = sorted((int(r["number"]), code(r["char"])) for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "brill" and r["number"])
num, xb = np.array(b).T
nxt = np.flatnonzero((np.diff(num) == 1) & (xb[:-1] >= 0) & (xb[1:] >= 0))


def one(a, c):
    return np.bincount(a * 37 + c, minlength=1369).astype(float)[None]


zall = cells(g, e)
for name, make, n in (("season 17", lambda x: grids([x]), x17), ("BRILL", lambda x: one(x[nxt], x[nxt + 1]), xb)):
    ok = n >= 0
    def f(x):
        q = make(x); w = expect(q); z = cells(q, w); use = w[0] > 1
        return uneven(q), np.corrcoef(z[use], zall[use])[0, 1]
    r = f(n)
    def mix():
        y = n.copy(); y[ok] = rng.permutation(n[ok]); return y
    c = np.array([f(mix()) for _ in range(2000)])
    print(f"  {name}: pairs {make(n).sum():,.0f}, U {r[0]:.0f} (chance {c[:, 0].mean():.0f}, P {pval(r[0], c[:, 0]):.4f}); correlation with the ten seasons {r[1]:+.3f} (spread {c[:, 1].std():.3f}, P {pval(r[1], c[:, 1]):.4f})")
