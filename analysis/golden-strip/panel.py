"Candidate (e): is the strip the lower end of the panels above it?   PY -B analysis/golden-strip/panel.py > analysis/golden-strip/panel.txt"
import sys; sys.path.insert(0, "analysis/golden-strip")
from lib import *
g = golden(); L = lit(g); print("agrees with the 2022 copy on lit places: %.4f" % (L == lit(golden(True))).mean())
print("e1. share of lit places by column, strip rows 676-767:", {f"{c}-{c+15}": round(L[676:768, c:c+16].mean(), 3) for c in range(304, 480, 16)}); print("    around the seam, column by column 378-392:", [round(x, 2) for x in L[676:768, 378:393].mean(0)])
C = lambda y0, y1, x0, x1: [int(((g[y0:y1, x0:x1] >= 200) == np.array(k, bool)).all(2).sum()) for k in ((1,1,1),(1,0,0),(0,1,0),(0,0,1),(0,1,1),(1,0,1),(1,1,0))]
for nm, b in (("bottom left panel", (386, 674, 0, 384)), ("strip, left", (676, 768, 0, 384)), ("bottom right panel", (386, 674, 386, 769)), ("strip, right", (676, 768, 386, 769)), ("top right panel", (0, 360, 386, 769))): print("    lit colours white red green blue cyan magenta yellow |", nm, C(*b))
print("e2, e3. rows 676-691 against rows 658-673")
for side, (x0, x1) in (("left", (0, 384)), ("right", (386, 769))):
    for s in (0, 1):
        up = dens(L[658+s:674:2, x0:x1], 0, 4).mean(0)
        for t in (0, 1):
            dn = dens(L[676+t:692:2, x0:x1], 0, 4).mean(0); r = {d: cor(up[max(0, -d):len(up)-max(0, d)], dn[max(0, d):len(dn)-max(0, -d)]) for d in range(-150, 151)}; b = max(r, key=r.get)
            print(f"    {side}, panel {'odd' if s else 'even'} rows, strip {'odd' if t else 'even'} rows: in place {r[0]:.3f}, beats {np.mean([r[0] > v for k, v in r.items() if k]):.3f} of shifts, best {r[b]:.3f} at {b}")
print("e4. even against odd rows, windows of 32 rows")
for side, (x0, x1) in (("left", (0, 384)), ("right", (386, 769))):
    for y in list(range(386, 640, 32)) + [642, 676, 706, 736]:
        n = 32; E = dens(L[y:y+n:2, x0:x1]); O = dens(L[y+1:y+n+1:2, x0:x1]); m = min(len(E), len(O)); E, O = E[:m], O[:m]
        r = {d: cor(E[:, 60:-60], O[:, 60+d:O.shape[1]-60+d]) for d in range(-60, 61)}; b = max(r, key=r.get)
        print(f"    {side} rows {y}-{y+n-1}: as they stand {r[0]:.3f}, best {r[b]:.3f} with odd rows taken {b} columns to the right; lit even {L[y:y+n:2, x0:x1].mean():.3f} odd {L[y+1:y+n+1:2, x0:x1].mean():.3f}")
