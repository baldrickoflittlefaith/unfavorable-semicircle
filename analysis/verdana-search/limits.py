"""The smallest and faintest line that would have been found in each picture: OUR OWN lines of 20 characters, drawn in and looked for.   PY -B analysis/verdana-search/limits.py > analysis/verdana-search/limits.txt     (writes limits.tsv; after scan.py)"""
import sys, json; sys.path.insert(0, "analysis/verdana-search")
from scan import *
D = json.load(open(WORK + "/limits.json")); L = [l.split("\t") for l in open(HERE + "pictures.tsv").read().split("\n")[1:] if l]; out = open(HERE + "limits.tsv", "w"); CASES = [(s, c) for s in (4, 6, 8, 12) for c in (1, .5, .25)]
out.write("picture\t" + "\t".join(f"{s} px, {c}" for s, c in CASES) + "\n"); g = np.random.default_rng(21)
for n, grp, w, h, _ in sorted(L, key=lambda l: int(l[2]) * int(l[3])):
    n = n.replace("/", "-"); a = np.load(f"{WORK}/pics/{n}.npy"); lim = limit_of(a, n); h, w = a.shape[:2]
    if h > 1100: a = a[:1100]                                          # the limit is that of the whole picture; the lines go into its upper part
    if w > 1500: a = a[:, :1500]
    h, w = a.shape[:2]; cell = []
    for s, c in CASES:
        hit = tot = 0; per = max(1, min(5, h // 40))
        while tot < 10:
            b, bx = a, []
            for _ in range(min(per, 10 - tot)):
                p = phrases(g, 1)[0]
                while len(p) < 20: p += " " + phrases(g, 1)[0]
                if h < drawing(p[:20].strip(), s, "outline").shape[0]: break
                b, q = plant(b, p[:20].strip(), s, "outline", c, g, [(u[0], u[2]) for u in bx])
                if q: bx.append(q)
            if not bx: break
            R = [q for q in search(b, turns=(0,), sizes=(s,), styles=("outline",), keep=8, top=100) if q["S"] > lim[s, "outline"]]; tot += len(bx)
            hit += sum(any(q["box"][0] < y1 and q["box"][2] > y0 and q["box"][1] < x1 and q["box"][3] > x0 for q in R) for y0, x0, y1, x1 in bx)
        cell.append(hit / tot if tot else -1)
    out.write(f"{n}\t" + "\t".join("%.1f" % x if x >= 0 else "-" for x in cell) + "\n"); out.flush()
    ok = {c: [s for s, k in CASES if k == c and cell[CASES.index((s, k))] >= .8] for c in (1, .5, .25)}; print(f"{n:45s} | smallest found in 8 of 10: full strength {min(ok[1], default='none')}, half {min(ok[.5], default='none')}, quarter {min(ok[.25], default='none')}", flush=True)
