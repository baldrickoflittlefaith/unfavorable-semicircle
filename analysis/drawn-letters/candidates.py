"""Places that both detectors put above the picture's own copies without text (change 8).   PY -B analysis/drawn-letters/candidates.py > analysis/drawn-letters/candidates.txt   (writes candidates.tsv)"""
import csv
H = "analysis/drawn-letters/"; rd = lambda f: csv.DictReader(open(H + f), delimiter="\t"); lim = {}
for r in rd("surrogates.tsv"): k = (r["picture"], r["reduced"], r["window"]); lim[k] = max(lim.get(k, -99), float(r["both"]))
box = lambda r: tuple(int(r[c]) for c in ("row0", "column0", "row1", "column1")); lap = lambda a, b: max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1])); area = lambda a: (a[2] - a[0]) * (a[3] - a[1])
N = [(r["picture"], int(r["position"]), float(r["both"]) - lim[r["picture"], r["reduced"], r["window"]], float(r["both"]), int(r["reduced"]), int(r["window"]), box(r)) for r in rd("scan.tsv")]; N = [n for n in N if n[2] > 0]
L = [(r["picture"], int(r["position"]), float(r["score"]) / max(float(r["limit"]), 1e-3), float(r["score"]), int(r["reduced"]), int(r["height"]), box(r)) for r in rd("line.tsv") if float(r["score"]) > float(r["limit"])]
print("places above the copies: scan.py", len(N), "| line.py", len(L)); out = []
def merge(v):
    o = []
    for t in sorted(v, key=lambda t: -t[2]):
        if not any(q[0] == t[0] and q[1] % 2 == t[1] % 2 and lap(q[6], t[6]) > .2 * min(area(q[6]), area(t[6])) for q in o): o.append(t)
    return o
both = {}
for n in N:
    for l in L:
        if n[0] == l[0] and n[1] % 2 == l[1] % 2 and n[4] * 8 < 4 * l[4] * l[5] and lap(n[6], l[6]) > .25 * min(area(n[6]), area(l[6])): both.setdefault(n, l)
for t in merge(list(both)): l = both[t]; out.append(("both", *t[:6], *t[6], l[2], l[4] * l[5])); print("BOTH  %-38s position %d  scan %.2f, above the copies by %.2f (1/%d, window %d) rows %d-%d columns %d-%d | line %.1f times the copies, band of %d pixels, rows %d-%d columns %d-%d" % (t[0], t[1], t[3], t[2], t[4], t[5], t[6][0], t[6][2], t[6][1], t[6][3], l[2], l[4] * l[5], l[6][0], l[6][2], l[6][1], l[6][3]))
for t in merge([n for n in N if n[2] >= 1 and n not in both]):
    if any(o[1] == t[0] and lap(o[7:11], t[6]) > 0 for o in out): continue
    out.append(("scan only", *t[:6], *t[6], "", "")); print("SCAN  %-38s position %d  %.2f, above the copies by %.2f (1/%d, window %d) rows %d-%d columns %d-%d" % (t[0], t[1], t[3], t[2], t[4], t[5], t[6][0], t[6][2], t[6][1], t[6][3]))
w = csv.writer(open(H + "candidates.tsv", "w"), delimiter="\t"); w.writerow("kind picture position above score reduced window row0 column0 row1 column1 line band".split()); w.writerows(out)
