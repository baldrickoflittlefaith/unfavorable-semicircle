"""All methods on twelve line pictures and four textures. From the project folder: python -B analysis/brother-corner/run.py > analysis/brother-corner/run.txt"""
import sys; sys.path.insert(0, "analysis/brother-corner")
import numpy as np, measure as ms, methods as mt, pictures as pc
from collections import Counter
P = [pc.lines(s) for s in range(11, 23)]; T = [(k, pc.texture(k, 9)) for k in ("clouds", "cells", "grain", "bricks")]; GEO = [0, 1, 2, 3, 6]
sys.stdout.reconfigure(line_buffering=True)
radii = {}
for w in (25, 29, 30, 50, 58, 59, 75, 100):
    for unit, u in (("half", 256), ("whole", 512)): radii.setdefault(round(min(w * u / 100, 256)), []).append(f"{w}% of {u}")
for w in (41, 42, 50): radii.setdefault(round(min(w * 5.12 / 2 ** .5, 256)), []).append(f"side {w}% of 512")
radii.setdefault(150, []).append("as BROTHER, 150")
S = {f"corner {st}, r {r} ({'; '.join(n)}), fade {f:.2f} {sd}": (lambda I, i, r=r, st=st, f=f, sd=sd: mt.corner(I, r, st, f, sd)) for st in ("linear", "curved") for r, n in sorted(radii.items()) for f in (0, .05, .1, .25, .5, 1) for sd in (("inside", "both") if f else ("inside",))}
print(f"corner: {len(radii)} radii {sorted(radii)}, {len(S)} settings")
S |= {f"edge, band {b}": (lambda I, i, b=b: mt.edge(I, b)) for b in (13, 26, 64, 128, 256)}
S |= {"mirror, one quarter": lambda I, i: mt.mirror(I), "mirror, strips of 64": lambda I, i: mt.mirror_strips(I), "offset only": lambda I, i: mt.offset(I), "nothing done": lambda I, i: I}
S |= {"diamond by hand, one state": lambda I, i: mt.corner(I, 150), "turned, corners filled": lambda I, i: mt.turned(I), "two states, diamond by hand (CONTROL)": lambda I, i: mt.corner(pc.changed(I, 50 + i), 150, state=I)}
S |= {"changed before the command, corner r 150": lambda I, i: mt.corner(pc.changed(I, 50 + i), 150), "changed after the command, corner r 150": lambda I, i: pc.changed(mt.corner(I, 150), 50 + i)}
W = {}
for n, f in S.items():
    M = [ms.marks(f(I, i)) for i, I in enumerate(P)]; k = np.array([m["M"] for m in M]).sum(0); g = sum(all(m["M"][i] for i in GEO) for m in M); a = sum(all(m["M"]) for m in M); W[n] = k, g, a, M
    md = lambda q: float(np.median([m[q] for m in M])); L = np.median([m["lev"] for m in M], 0)
    print(f"{n} | passes of 12, M1 to M7: {' '.join(map(str, k))} | geometry {g}, all {a} | r {md('r'):.0f}, hard {md('hard'):.2f}, on top {md('on_top'):+.2f}, equal inside {md('inside'):.3f}, levels {L[0]:.2f} {L[1]:.2f} {L[2]:.2f}, within {[max(m['within']) for m in M]}, between {[min(m['between']) for m in M]}")
C = {n: v for n, v in W.items() if n.startswith("corner")}
print("\nSUMMARY"); print("corner settings that pass the geometry in 9 of 12:", len([1 for v in C.values() if v[1] >= 9]), "of", len(C))
for n, v in C.items():
    if v[1] >= 9: print("  ", n, "| equal inside, lowest of 12: %.3f" % min(m["inside"] for m in v[3]), "| M5, M6 pass", v[0][4], v[0][5])
print("corner settings that pass all seven in 9 of 12:", [n for n, v in C.items() if v[2] >= 9], "| in any picture:", sum(v[2] > 0 for v in C.values())); print("corner settings with M6 in any picture:", sum(v[0][5] > 0 for v in C.values()), "| with M5 in any picture:", sum(v[0][4] > 0 for v in C.values()))
print("\nTEXTURES (M1 to M4 and M7 only)")
for n in [q for q in S if q.startswith(("corner linear, r 150", "corner linear, r 128", "corner linear, r 256", "corner curved, r 150")) or not q.startswith("corner")]:
    if "state" in n and "CONTROL" in n or n.startswith("changed"): continue
    print(n); [print("   ", t, ms.line(ms.marks(S[n](I, 0)))) for t, I in T]
print("\nWIDTH: integer Widths with a half diagonal of 150 to 151 (or 149 to 152)")
for unit, f in (("Width% of 256", 2.56), ("Width% of 512", 5.12), ("side = Width% of 512", 5.12 / 2 ** .5)): print("  ", unit, [w for w in range(101) if 150 <= w * f <= 151], [w for w in range(101) if 149 <= w * f <= 152], "| step %.2f pixels, so any size is met to within 1.5 pixels by chance in %.0f%% of cases" % (f, min(3 / f, 1) * 100), "| Width 50 gives r = %.0f" % min(50 * f, 256))
