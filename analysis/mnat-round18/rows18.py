"""rows18.py SCANDIR: test A3, the candidates among the distances found by scan18.py. Marks in CHECKS.txt.   python3 -B rows18.py SCANDIR > rows18.txt"""
import sys, glob, collections
T = collections.defaultdict(list)
for f in sorted(glob.glob(sys.argv[1] + "/rows*.tsv")):
    for l in open(f): n, ch, t, L, r, r2, rm, m = l.rstrip("\n").split("\t"); T[n, int(ch)].append((int(t), int(L), float(r), float(r2), float(rm), int(m)))
print("sides of a sound with a likeness of 0.5 or more somewhere: %d" % len(T)); C = 0
for (n, ch), v in sorted(T.items()):
    g = [x for x in v if x[2] - x[3] >= .05 and x[2] - x[4] >= .15]; runs = []; cur = g[:1]
    for a, b in zip(g, g[1:]):
        if b[0] - a[0] <= 12 and (b[0] - a[0] == 4 or a[0] > 3600) and abs(a[1] - b[1]) <= max(1, a[1] / 2000): cur.append(b)
        else:
            if len(cur) >= 3: runs.append(cur)
            cur = [b]
    if len(cur) >= 3: runs.append(cur)
    if not runs: continue
    C += 1; R = collections.Counter()
    for u in runs: R[round(sum(x[1] for x in u) / len(u))] += len(u)
    b = max(runs, key=len); print("%-26s side %d: %4d stretches with 0.5 or more, %4d fall, %4d in %d runs; distances (stretches): %s; longest run %d to %d s at %d, likeness %.2f, twice %.2f, %d times %.2f" % (n[:26], ch, len(v), len(g), sum(map(len, runs)), len(runs), ", ".join("%d (%d)" % z for z in R.most_common(6)), b[0][0], b[-1][0] + 4, b[0][1], *(sum(x[i] for x in b) / len(b) for i in (2, 3)), b[0][5], sum(x[4] for x in b) / len(b)))
print("candidates: %d sides" % C)
