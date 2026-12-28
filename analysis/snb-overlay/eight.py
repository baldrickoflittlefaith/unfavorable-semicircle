"""eight.py : the eight soundtracks without a match. How much of each could be judged at all, and is there an excess of weak hits (0.36 to 0.5)?"""
import collections
from plain import *
from other_way import examples, TEN
g, tm, short = examples(); L = collections.Counter(); J = collections.Counter(); h, f, used, PC, names = pickle.load(open(f"{W}/b-real.pkl", "rb")); ex = [(k+c, a, d, q) for q, (k, c, a, d) in g.items() if d >= .088]; good = {e[3] for e, u in zip(ex, used) if u}
for l in open(f"{H}/../sn-samples/sounds-BR.tsv"):
    k, c, a, d, q, _ = l.rstrip("\n").split("\t"); L[k+c] += float(d); J[k+c] += float(d)*(q in good)
print("share of the time in groups whose example passed all rules:", ", ".join(f"{n} {J[n]/L[n]:.0%}" for n in TEN))
for s in "ab":
    for w in ("real", "back", "other"):
        d = pickle.load(open(f"{W}/{s}-{w}.pkl", "rb")); h, f, names = d[0], d[1], d[-1]; i = np.flatnonzero((f[:, 0] >= .36)&(f[:, 3] < .6*f[:, 0])); h, f = h[i], f[i]; q = of(names, h[:, 4], f[:, 2], h[:, 3]).max(1) < .4; h, f = h[q], f[q]; n = {}
        for x, y in zip(h, f): k = names[int(x[4])]; n.setdefault(k, {}); p = round(y[2], 1); n[k][p] = max(n[k].get(p, 0), y[0])
        print("search", s.upper(), w, "| different places over 0.36, 0.40, 0.45, highest:", ", ".join(f"{k} {sum(v >= .36 for v in n[k].values())} {sum(v >= .4 for v in n[k].values())} {sum(v >= .45 for v in n[k].values())} {max(n[k].values()):.2f}" for k in names if k in n))
