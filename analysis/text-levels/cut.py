"""cut.py SCANDIR ITEMS LOOPS.tsv OUT.tsv [k n]: do the overtones of a repeating stretch stop suddenly, as those of smooth text do at half the number of characters?"""
import sys, json, collections, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).parent)); import loops as L
its = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(sys.argv[2], encoding="utf-8")}; nm = collections.defaultdict(list)
for i, c in its.items(): nm[c[5]].append(i)
S = collections.defaultdict(set)
for l in open(sys.argv[3], encoding="utf-8"):
    c = l.split("\t")
    if c[0] != "p" and 1 <= int(c[7]) <= 31 and float(c[17]) > .003: S[c[1]].add((int(c[2]), float(c[3]), float(c[4]), float(c[5])/1000))
k0, n0 = map(int, sys.argv[5:7]); out = open(sys.argv[4], "w"); print("name\tch\tfrom\tto\tround_ms\trounds\tlast\tdrop_db\tmean\tlowest\thighest\tchars_per_s_if_2H+1", file=out)
for name in sorted(S)[k0::n0]:
    it = its[nm[name][0]]; J = sorted(S[name]); X = L.load_all(it, [(max(0, (a+b)/2-w/2), w) for q, a, b, per in J for w in [min(b-a, max(2, min(12*per, 60)))]])
    for (q, a, b, per), x in zip(J, X):
        if len(x) < 100: continue
        x = x[:, q]; pp = L.refine(x, per*int(it[1]), .2); K = int(min(60, pp/2.2)); F = L.rounds(x, pp, K); c = F.mean(0); d = 20*np.log10(np.abs(c)+1e-9); d[0] = -999; m = d.max(); best = (-99, 0)
        for H in range(1, min(31, K-5)):
            if d[H] > m-30: best = max(best, (d[max(1, H-2):H+1].max()-d[H+1:H+6].max(), H))
        if best[0] >= 25: y = np.fft.irfft(c*(2*K+2), 2*K+2); print(name, q, a, b, round(per*1000, 4), len(F), best[1], round(best[0], 1), round(c[0].real, 3), round(y.min(), 3), round(y.max(), 3), round((2*best[1]+1)/per, 1), sep="\t", file=out, flush=True)
