"""L1 of CHECKS.txt: how much two halves agree in shuffled copies that are as uneven as the real series.   python -B analysis/neighbor-sounds/given.py > analysis/neighbor-sounds/given.txt"""
from common import *

rng = np.random.default_rng(2)
data = ordered(load())
parts = [data[s]["x"] for s in SEASONS]
ia, ib = [SEASONS.index(s) for s in A], [SEASONS.index(s) for s in B]


def m(g):
    e = expect(g); d = g - e
    return uneven(g.sum(0)), np.corrcoef(cells(g[ia], e[ia]), cells(g[ib], e[ib]))[0, 1], ((d.sum(0) ** 2 - (d ** 2).sum(0)) / np.maximum(e.sum(0), 1e-9)).sum(), uneven(g[ia].sum(0)), uneven(g[ib].sum(0))


real = m(grids(parts))
c = np.array([m(grids([rng.permutation(x) for x in parts])) for _ in range(40000)])
k = c[abs(c[:, 0] - real[0]) <= 30]
print(f"40,000 shuffles; U at least {real[0]:.0f}: {(c[:, 0] >= real[0]).sum()} (P {pval(real[0], c[:, 0]):.4f}). U within 30 of it: {len(k)}")
for i, n in ((1, "R1 correlation of the halves"), (2, "R3 agreement of the seasons"), (3, "U of half A"), (4, "U of half B")):
    print(f"  {n:30} real {real[i]:8.3f}; all copies {c[:, i].mean():8.3f}; copies as uneven {k[:, i].mean():8.3f}, spread {k[:, i].std():.3f}, share at least as high {(k[:, i] >= real[i]).mean():.2f}")
