"""judge.py SURVEY.tsv VALUES.tsv: the marks of CHECKS.txt. Prints PASS, NEARLY and counts of the rest."""
import sys, collections
R = collections.defaultdict(list); names = {}; E = {}
for l in open(sys.argv[1]):
    c = l.rstrip("\n").split("\t")
    if c[0] == "id": continue
    k = (c[0], c[1]); names[k] = c[-1]
    if c[3] == "edge": E[k] = (float(c[4]), float(c[5])); R[k]
    if c[3] != "rate": continue
    r, line, t, wt, sh, ws = map(float, c[4:10]); blk = bool(c[10]); oth = float(c[11] or 0) if c[2] == 'opus' else 1e9
    if line >= 10 and t >= 2*wt and (sh >= ws+.05 or t >= wt+.15) and (not blk or line >= 10*max(oth, 1)): R[k].append((r, line, t, wt, sh))
V = {tuple(l.split("\t")[:2]): l.rstrip("\n").split("\t") for l in open(sys.argv[2])}
out = collections.defaultdict(list)
for k in R:
    b = []
    for x in sorted(R[k], key=lambda x: -x[1]):
        if all(abs(x[0]-y[0]) > .1 for y in b): b.append(x)
    rec = [(x[0], y[0]) for x in b for y in b if y[0] < x[0]*.51 and abs(x[0]/y[0]-round(x[0]/y[0])) < .002]
    v = V.get(k); h = v and v[5] == "same"; near = v and int(v[4]) >= 1
    c = "PASS" if h or rec else "NEARLY" if b or near else "no"
    out[c].append((names[k], k, "edge %.0f Hz %.0f dB" % E[k], "HEIGHTS "+v[6] if h or near else "", "records "+str(rec[:4]) if rec else "", "clock "+" ".join("%.2f(%.0f,%.2f/%.2f,%.2f)" % x for x in b[:10]) if b else ""))
for c in ("PASS", "NEARLY"):
    print("==", c, len(out[c]))
    for x in sorted(out[c]): print("  ", x[0], x[1][0], x[1][1], "|", " | ".join(y for y in x[2:] if y))
print("== no", len(out["no"]), "sides"); 
