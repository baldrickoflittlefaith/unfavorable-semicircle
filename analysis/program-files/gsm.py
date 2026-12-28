"""gsm.py CORPUS LOCK.f32 NOISE.pkl OUT.tsv [--known] : LOCK's right channel and the noises 621998 and 781246 against every different file of 72,000 bytes or more (LOCK) or 100,000 (noises), by the frames that begin with 1101:
screen2.py of analysis/lock-right2, all 33 offsets, both directions, every place. --known: stretches of six files of the corpus are made into such patterns, 4% of the marks lost and as many false ones added, and must be found."""
import sys, os, pickle, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H+"/../lock-right2", H+"/../lock-right"]
from screen2 import screen2; from screen import pattern, FIRST
C = sys.argv[1]; B = np.memmap(C+".bin", "u1", "r"); I = [l.rstrip("\n").split("\t") for l in open(C+".tsv")]; R = {"LOCK": (pattern(sys.argv[2])[FIRST:], 72000)}; d = pickle.load(open(sys.argv[3], "rb"))
for k, nm in (("f47ccf3f", "S15-621998"), ("5e1085c4", "S15-781246")):       # marks as in analysis/season15/files/gsm.py
    x = [v for m, v in d.items() if m.startswith(k)][0]["a"][:, 0].astype("f8"); f = x[32:32+(len(x)-32)//160*160].reshape(-1, 160); g = np.sqrt(((f[1:]-f[:-1])**2).mean(1)); on = np.nonzero(f.std(1) > .01)[0]; r = np.zeros(on[-1]-7+1, "f4"); A = np.nonzero(g[:on[-1]] > .15)[0]+1-7; r[A[(A >= 0) & (A < len(r))]] = 1; R[nm] = (r, 100000)
for nm, (r, _) in R.items(): print(nm, len(r), "blocks,", int(r.sum()), "marks", flush=True)
if "--known" in sys.argv:
    g = np.random.default_rng(1); J = [i for i in I if int(i[1]) > 3000000]; ok = {n: 0 for n in R}
    for i in g.choice(len(J), 6, replace=False):
        a = np.asarray(B[int(J[i][0]):int(J[i][0])+int(J[i][1])][:20000000])
        for nm, (r, _) in R.items():
            n = len(r); o = int(g.integers(33)); m = (len(a)-o)//33; s = int(g.integers(max(1, m-n))); q = (a[o::33][s:s+n] >> 4 == 13).astype("f4"); t = q.copy(); k = np.flatnonzero(q); t[k[g.random(len(k)) < .04]] = 0; t[g.integers(0, len(t), max(1, len(k)//25))] = 1; z = screen2(t, a, [o]); hit = abs(z[3]-s) <= 1; ok[nm] += hit; print("OURS", nm, "marks", int(q.sum()), "phi %.3f" % z[0], "right place" if hit else "WRONG PLACE", flush=True)
    print(ok, "of 6"); sys.exit()
with open(sys.argv[4], "w") as out:
    for q in I:
        z = int(q[1])
        if z < 72000: continue
        a = np.asarray(B[int(q[0]):int(q[0])+z])
        for nm, (r, least) in R.items():
            if z >= least and z/33 > len(r)/3: b = screen2(r, a); out.write(f"{nm}\t{b[0]:.3f}\t{b[1:]}\t{z}\t{q[4]}\t{q[5]}\n"); out.flush()
