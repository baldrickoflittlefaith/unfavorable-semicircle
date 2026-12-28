"Candidate (d): one picture laid out by a rule. Odd density foretold from the even one.   PY -B analysis/golden-strip/rules.py > analysis/golden-strip/rules.txt"
import sys, itertools; sys.path.insert(0, "analysis/golden-strip")
from lib import *; from scipy.ndimage import map_coordinates
L = lit(golden())[676:768, :384]; Lr = lit(golden())[676:768, 386:769]
def fields(L): return dens(L[::2]), dens(L[1::2])
def pred(E, dy, dx, sy, sx, k):
    "odd (r, c) = even (r*sy + dy, c*sx + dx + k*r); rows are rows of a set"
    r, c = np.mgrid[:46, :E.shape[1]]; y = (r-22.5)*sy+22.5+dy; x = (c-192)*sx+192+dx+k*(r-22.5); ok = (y >= 0) & (y <= 45) & (x >= 0) & (x <= E.shape[1]-1); return map_coordinates(E, [y, x], order=1), ok
S = np.round(2**np.arange(-1, 1.01, .25), 3)
R = {"nothing moved": [(0, 0, 1, 1, 0)], "columns": [(0, x, 1, 1, 0) for x in range(-80, 81)], "rows": [(y, 0, 1, 1, 0) for y in np.arange(-20, 20.5, .5)], "rows and columns": [(y, x, 1, 1, 0) for y in range(-16, 17) for x in range(-60, 61, 2)],
 "and height": [(y, x, s, 1, 0) for y in range(-16, 17, 2) for x in range(-60, 61, 4) for s in S], "and width": [(y, x, 1, s, 0) for y in range(-16, 17, 2) for x in range(-60, 61, 4) for s in S], "and slant": [(y, x, 1, 1, k) for y in range(-16, 17, 2) for x in range(-60, 61, 4) for k in np.arange(-1, 1.01, .25)]}
def table(E, O, title):
    print(title); parts = {"left": np.s_[:, :192], "right": np.s_[:, 192:], "upper": np.s_[:23], "lower": np.s_[23:]}; other = dict(left="right", right="left", upper="lower", lower="upper"); H = {k: np.zeros(O.shape, bool) for k in parts}
    for k, s in parts.items(): H[k][s] = 1
    for nm, G in R.items():
        res = []
        for q in G:
            p, ok = pred(E, *q); res.append([cor(p[ok & H[k]], O[ok & H[k]]) if (ok & H[k]).sum() >= .5*H[k].sum() else -9 for k in parts])
        res = np.array(res); o = []
        for i, k in enumerate(parts):
            valid = np.where(res[:, list(parts).index(other[k])] > -9, res[:, i], -9); b = valid.argmax(); o.append(f"{k} -> {other[k]} {valid[b]:.2f}/{res[b, list(parts).index(other[k])]:.2f} at {tuple(round(float(z), 2) for z in G[b])}")
        print(f"  {nm} ({len(G)}): " + " | ".join(o), flush=True)
E, O = fields(L); print("rule = (rows of a set, columns, height scale, width scale, slant); chosen/held-out")
table(E, O, "STRIP, left half: odd from even"); table(dens(L[::4]).repeat(2, 0)[:46], dens(L[2::4]).repeat(2, 0)[:46], "CONTROL: rows 2, 6, 10 from rows 0, 4, 8")
g = np.random.default_rng(4); print("PLANTED: the even picture moved and drawn again as dots at the odd rows' own density")
for q in ((0, 24, 1, 1, 0), (-7, 0, 1, 1, 0), (-4, 11, 1.19, 1, 0)):
    p, ok = pred(dens(L[::2], .8, 2), *q); table(E, dens(g.random(p.shape) < p*L[1::2].mean()/p.mean()), f" true rule {q}")
print("SEAMS, profile of 3 rows (or 24 columns) against 3 rows; in place, share of shifts beaten")
def seam(a, b, m):
    r = {d: cor(a[max(0, -d):len(a)-max(0, d)], b[max(0, d):len(b)-max(0, -d)]) for d in range(-m, m+1)}; return f"{r[0]:.2f}, beats {np.mean([r[0] > v for k, v in r.items() if k]):.2f}, best {max(r.values()):.2f} at {max(r, key=r.get)}"
print("  even above odd:", seam(E[-3:].mean(0), O[:3].mean(0), 150)); print("  odd above even:", seam(O[-3:].mean(0), E[:3].mean(0), 150)); print("  rows cut at random as a control, even 20-22 above even 23-25:", seam(E[20:23].mean(0), E[23:26].mean(0), 150))
print("  even left of odd:", seam(E[:, -24:].mean(1), O[:, :24].mean(1), 15)); print("  odd left of even:", seam(O[:, -24:].mean(1), E[:, :24].mean(1), 15)); print("  control, even columns 168-191 left of 192-215:", seam(E[:, 168:192].mean(1), E[:, 192:216].mean(1), 15))
