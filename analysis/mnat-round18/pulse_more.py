"""pulse_more.py WORK: follow-up of test A1. Where are the planted texts lost? (after read18.py, which writes them)   python -B pulse_more.py WORK > pulse_more.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, glob, collections, pathlib, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan18 as s, read18 as r
T = collections.defaultdict(lambda: [0, 0, 0, 0])
rng = np.random.default_rng(18)
for i in range(60):   # the same draws as in read18.plants, to know each spacing
    f = glob.glob(str(pathlib.Path(sys.argv[1]) / ("p%d.*" % i)))[0]; e = "AAC" if f.endswith("m4a") else "Vorbis"; best = None; n = 0; sp = None
    for _, X in s.stream(f):
        for sg in (1, -1):
            q = s.pulse_test(sg * (X[:, 0] * 128).astype("f4"))
            if not q or np.median(q[6]) > -30: continue
            n = 1; sp = q[0] / s.R * 1e3; c = r.codes(q[5], q[6])
            if c is None: continue
            k = np.round(c); m = np.array([np.mean(c[k == v]) for v in k]); fr = r.fits(m).mean(); best = max(best or 0, fr)
    k = (e, "not listed" if not n else "under 12 ms" if sp < 12 else "12 to 25 ms" if sp < 25 else "over 25 ms"); T[k][0] += 1; T[k][1] += best is not None and best >= .8
for k, v in sorted(T.items()): print("%-7s %-12s %2d plants, %2d with 80%% of their averaged heights on characters" % (*k, v[0], v[1]))
print("listed as regular flat pulses: %d of 60" % sum(v[0] for k, v in T.items() if k[1] != "not listed"))
