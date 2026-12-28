"""fourth.py PIECES SURVEY.tsv OUT.tsv: measurement F of CHECKS.txt."""
import sys, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from measure import *
D = pathlib.Path(sys.argv[1]); o = open(sys.argv[3], "a"); done = {tuple(l.split("\t")[:2]) for l in open(sys.argv[3])}
for l in open(sys.argv[2]):
    c = l.rstrip("\n").split("\t")
    if c[3] != "edge" or float(c[5]) < 15 or tuple(c[:2]) in done: continue
    X = dict(sides(np.load(D/(c[0]+".npy"))))[c[1]]; at = float(c[4]); s = 0
    for v in X:
        v = v.astype("f8"); e = np.flatnonzero(np.abs(v) > 1e-3)
        if len(e) < 1000: continue
        w = v[e[0]:e[-1]+1]; w = np.clip((w-w.mean())/w.std(), -4, 4); y = np.zeros(2*N); P = sf.irfft(np.pad(sf.rfft(np.pad(w, (0, N-len(w)))), (0, N//2)), 2*N)*2; y = P**4; y[:2*len(w)] -= y[:2*len(w)].mean(); y[2*len(w):] = 0; s = s+np.abs(sf.rfft(y))**2
    if isinstance(s, int): continue
    s = s[:int(12000*N/FS)]; f = np.arange(len(s))*FS/N; r = s/(median_filter(s, 301, mode="nearest")+1e-20); m = lambda a, b: (f >= a*at) & (f < b*at); k = np.flatnonzero(m(1.96, 2.20)); k = k[np.argmax(r[k])]; luck = max(r[m(1.72, 1.96)].max(), r[m(2.20, 2.44)].max()); q = f[k]; base = 50 if c[2] == "opus" else 44100/1024; blk = abs(q/base-round(q/base))*base < .06
    ok = r[k] >= 10 and r[k] >= 3*luck and not (blk and c[2] != "opus")
    o.write("\t".join([c[0], c[1], c[2], "%.0f" % float(c[5]), "%.1f" % at, "%.3f" % q, "%.1f" % r[k], "%.1f" % luck, "block" if blk else "", "PASS" if ok else "", c[-1]])+"\n"); o.flush()
