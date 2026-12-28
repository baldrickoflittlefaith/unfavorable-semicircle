"""leads.py RESULT.tsv : the marks of CHECKS.txt on seek.py's output. Prints file names (last part only) and scores."""
import sys, collections
r = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; G = collections.defaultdict(list)
for q in r: G[q[0], q[1], q[4]].append(q)
sh = lambda q: f"value {int(q[2]):>9,} {float(q[5]):.3f} next {float(q[6]):.3f} parts {q[7]:>2} at {int(q[8]):>11,} {q[9].split('/')[0]}/.../{q[9].split('/')[-1]}"
for k, v in G.items():
    L = [q for q in v if float(q[5]) >= .45 and float(q[6]) < .7*float(q[5]) and int(q[7]) >= 10]; v.sort(key=lambda q: -float(q[5])); u = {q[2] for q in L}; med = sorted(float(q[5]) for q in v)[len(v)//2]
    print(f"{' '.join(k):34s} pieces {len({q[2] for q in v}):3d}; leads {len(u):2d}; middle of best places {med:.3f}; highest:"); [print("      "+("LEAD " if q in L else "     ")+sh(q)) for q in (L[:12] or v[:3])]
print("\nLINES: best places of different pieces of one sound that lie in one file as far apart as in the sound (within 10), likeness 0.3 or more")
for k, v in G.items():
    d = 2 if k[1] == "vox" else .5 if k[1].startswith("s16") else 1; s = -1 if k[2] == "back" else 1; H = collections.defaultdict(list); n = 0
    for q in v:
        if float(q[5]) >= .3: H[q[9]].append((int(q[2])/d, s*int(q[8]), float(q[5])))
    out = [(a, b, f) for f, w in H.items() for i, a in enumerate(w) for b in w[:i] if a[0] != b[0] and abs((a[1]-b[1])-(a[0]-b[0])) <= 10]; ps = {x[0] for a, b, f in out for x in (a, b)}; print(f"{' '.join(k):34s} pieces at 0.3 or more: {len({q[2] for q in v if float(q[5]) >= .3}):3d}; on a line with another: {len(ps)}", {f.split('/')[-1] for *_, f in out} or "")
