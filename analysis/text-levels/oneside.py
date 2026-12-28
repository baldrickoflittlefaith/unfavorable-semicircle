"""oneside.py SCANDIR OUT.tsv: search C. Joins the one-sided windows of scan.py into stretches and lists them, by soundtrack and side."""
import sys, json, pathlib, collections
rows = []
for f in sorted(pathlib.Path(sys.argv[1]).glob("*.json")):
    d = json.load(open(f))
    for q in range(1 if d["same"] else d["ch"]):
        for w in (.05, .4, 3.):
            S = []
            for a in sorted(x for x in d["one"][q] if x[0] == w):
                if S and a[1]-S[-1][1] < 1.6*w: s = S[-1]; s[1] = a[1]; s[2] = min(s[2], a[2]); s[3] = max(s[3], a[3]); s[4] += a[4]; s[5] += a[5]; s[6] += a[6]; s[7] += 1
                else: S.append([a[1], a[1], a[2], a[3], a[4], a[5], a[6], 1])
            for s in S: n = s[7]; rows.append((d["name"], q, w, round(s[0], 2), round(s[1]+w, 2), n, s[2], s[3], round(s[4]/n, 3), round(s[5]/n, 3), round(s[6]/n/w/2)))
open(sys.argv[2], "w").write("name\tch\twindow\tfrom\tto\twindows\tlowest\thighest\tmiddle\tspread\tswings_per_s\n"+"\n".join("\t".join(map(str, r)) for r in rows)+"\n")
c = collections.defaultdict(lambda: [0, 0, 0., None])
for r in rows: k = c[(r[0], r[1], r[2])]; k[0] += 1; k[1] += r[5]; k[2] = max(k[2], r[4]-r[3]); k[3] = k[3] or r
for k, v in sorted(c.items()): print("%-42s %d %4.2f  stretches %5d windows %6d longest %8.1f s | first %s" % (k[0][:42], *k[1:], v[0], v[1], v[2], v[3][3:]))
