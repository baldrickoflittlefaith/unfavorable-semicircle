"""edges.py SCANDIR ONESIDE.tsv OUT: search (c). One-sided stretches within 3 s of a border between sound and at least 1 s of silence, or of the start or end of the file."""
import sys, json, glob, numpy as np
D = sys.argv[1]; J = {}; 
for f in glob.glob(D+"/*.json"): d = json.load(open(f)); J.setdefault(d["name"], []).append(d["id"])
E = {}
def edges(name, q):
    if (name, q) not in E:
        o = []
        for i in J[name]:
            try: x = np.load(D+"/ms/%s_%s.npy" % (i, q))
            except OSError: continue
            n = len(x)//100; s = np.abs(np.diff(x[:n*100].reshape(n, 100), axis=1)).max(1) > 2e-4; e = np.flatnonzero(np.diff(np.r_[0, s.astype(int), 0])).reshape(-1, 2); m = []
            for a, b in e:
                if m and a-m[-1][1] < 10: m[-1][1] = b
                else: m.append([a, b])
            o += [v/10 for ab in m for v in ab]
        E[name, q] = np.array(o or [-99])
    return E[name, q]
R = [l.rstrip("\n").split("\t") for l in open(sys.argv[2])][1:]; out = []
for r in R:
    a, b = float(r[3]), float(r[4]); e = edges(r[0], r[1]); k = np.min(np.minimum(np.abs(e-a), np.abs(e-b)))
    if k <= 3 and b-a < 60: out.append("\t".join(r+["%.1f" % k]))
open(sys.argv[3], "w").write("name\tch\twindow\tfrom\tto\twindows\tlowest\thighest\tmiddle\tspread\tswings_per_s\tto_border\n"+"\n".join(out)+"\n"); print(len(out))
