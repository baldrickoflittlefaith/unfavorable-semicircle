"Are the bands on odd rows half a spacing away from those on even rows?   PY -B analysis/golden-strip/period.py > analysis/golden-strip/period.txt"
import sys; sys.path.insert(0, "analysis/golden-strip")
from lib import *
L = lit(golden())[676:768, :384]; E, O = dens(L[::2]), dens(L[1::2])
def across(a, b, lo, hi):
    "likeness of b's columns 100+d.. with a's columns, d = lo..hi, the rows kept"
    return {d: cor(a[:, max(0, -d):384-max(0, d)], b[:, max(0, d):384-max(0, -d)]) for d in range(lo, hi+1)}
def tops(r): return [(d, round(r[d], 2)) for d in r if d-1 in r and d+1 in r and r[d] > r[d-1] and r[d] >= r[d+1] and r[d] > .2]
for nm, s in (("all rows", np.s_[:]), ("rows 676-705", np.s_[:15]), ("rows 706-737", np.s_[15:31]), ("rows 738-767", np.s_[31:])):
    print(nm, "| even with itself, tops:", tops(across(E[s], E[s], 30, 150)), "| odd with itself:", tops(across(O[s], O[s], 30, 150)), "| odd lies right of even by:", tops(across(E[s], O[s], -100, 100)))
