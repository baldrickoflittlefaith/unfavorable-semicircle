"""Both detectors on every soundtrack, one reading of each file.  TORCHPYTHON -B all.py LIST RECUR.tsv BEAT.tsv"""
import sys, os, numpy as np, time
from recur import *; from beat import bands, change, beat
done = {l.split("\t")[0] for l in open(sys.argv[2])} if os.path.exists(sys.argv[2]) else set(); rng = np.random.default_rng(3); t0 = time.time(); PART = 7200
for l in open(sys.argv[1]):
    q = l.rstrip("\n").split("\t"); nmf = q[-1].split("/")[-1][:60]
    if q[0] in done: continue
    A, B = [], []; sec = float(q[1]); np_ = max(1, int(np.ceil(sec/PART)))
    for part in range(np_):
        x = load(q[-1], min(2, int(q[2])), part*PART, PART if np_ > 1 else None); tag = " %d/%d" % (part+1, np_) if np_ > 1 else ""
        for nm, c in channels(x) if len(x) > 3*R else []:
            nm += tag
            if np.abs(x[:, c]).max() < 1e-3: A.append((nm+" silent",)+(0,)*8); continue
            A += rows_of(x[:, c], nm, rng); S = bands(x[:, c])
            for w in (3, 10, 40):
                if len(S) > 4*w+300: r, sh, v, m = beat(change(S, w), min(60, len(S)/100)); B.append((nm, w/100, r, 1/r, sh, v, m))
        del x
    with open(sys.argv[3], "a") as o:
        for r in B or [("-", 0, 0, 0, 0, 0, 0)]: o.write("%s\t%s\t%s\t%g\t%.4f\t%.4f\t%.2f\t%.1f\t%d\t%s\n" % ((q[0], q[1])+r+(nmf,)))
    with open(sys.argv[2], "a") as o:
        for r in A or [("under 3 s",)+(0,)*8]: o.write("%s\t%s\t%s\t%g\t%d\t%.2f\t%.2f\t%.0f\t%.2f\t%.2f\t%.0f\t%s\n" % ((q[0], q[1])+tuple(r)+(nmf,)))
    print(q[0], q[1], "%.0f" % (time.time()-t0), nmf, flush=True)
