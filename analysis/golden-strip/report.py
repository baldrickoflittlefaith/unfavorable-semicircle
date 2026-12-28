"Sums up the searches.   PY -B analysis/golden-strip/report.py > analysis/golden-strip/report.txt"
import glob
R = [l.rstrip("\n").split("\t") for i in range(3) for l in open(f"analysis/golden-strip/real-{i}.tsv") if not l.startswith("source")]
def pairs(R):
    P = {}
    for r in R: P.setdefault((r[0], r[1]), {})[r[2]] = [float(x) for x in r[3:]]
    return {k: v for k, v in P.items() if len(v) == 2}
def same(v): a, b = v["left"], v["right"]; return a[2] == b[2] and abs(a[3]-b[3]) <= 2 and abs(a[4]-b[4]) <= 2 and abs(a[5]/b[5]-1) < .27 and abs(a[6]/b[6]-1) < .27
def low(v): return min(v["left"][1], v["right"][1])
P = pairs(R); show = lambda k, v: f"{k[1]:10s} {k[0]:44s} chosen {v['left'][0]:.2f} {v['right'][0]:.2f} | held-out {v['left'][1]:.2f} {v['right'][1]:.2f} | same place: {same(v)} | turn, row, column (cells), scales, slant {v['left'][2:]} {v['right'][2:]}"
print("sources x maps x sets:", len(P), "| the two halves chose the same place in", sum(map(same, P.values())), "| held-out 0.6 or more both ways:", sum(low(v) >= .6 for v in P.values()))
for k, v in P.items():
    if same(v): print("  same place:", show(k, v))
for s in ("even", "odd"):
    for g in (True, False):
        v = sorted(((low(v), k) for k, v in P.items() if k[1] == s and k[0].startswith("GOLDEN") == g), reverse=True); print(f"\n{s} set, {'GOLDEN and its panels' if g else 'all other pictures'}: {len(v)}; best five by the lower held-out score")
        for _, k in v[:5]: print("  ", show(k, P[k]))
print("\nPLANTED")
hit = n = 0; false = 0
for i in range(3):
    f = [l.rstrip("\n") for l in open(f"analysis/golden-strip/planted-{i}.tsv")]; Q = pairs([l.split("\t") for l in f if l[0] != "#" and not l.startswith("source")]); T = [l for l in f if l[0] == "#"]
    for q, t in enumerate(T):
        print(t); w = [v for k, v in Q.items() if k[1] == f"planted {q}"]; u = [v for k, v in Q.items() if k[1] == f"unrelated {q}"]; ok = any(low(v) >= .6 and same(v) for v in w); n += 1; hit += ok; false += any(low(v) >= .6 and same(v) for v in u)
        b = max(w, key=low); print(f"   {'FOUND' if ok else 'missed'}: chosen {b['left'][0]:.2f} {b['right'][0]:.2f}, held-out {b['left'][1]:.2f} {b['right'][1]:.2f}, same place {same(b)}, {b['left'][2:]} {b['right'][2:]} | unrelated source, best lower held-out {max(map(low, u), default=-9):.2f}")
print(f"\nplanted copies found: {hit} of {n}; unrelated sources passing: {false} of {n}")
