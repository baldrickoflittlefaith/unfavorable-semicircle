"""Test 3a.   python -B same.py A B [OFFSET]   needs notes-A-0.40.tsv and with-A-B.tsv in FOLDER; prints one line for each window of 20 s"""
import sys, os, collections, numpy as np; from pathlib import Path; import voices; from alike import *
W = Path(os.environ["WORK"]); a, b = sys.argv[1:3]; w = float(sys.argv[3]) if len(sys.argv) > 3 else 20.; rg = np.random.default_rng(3)
V, mem = voices.voices(W / ("notes-%s-0.40.tsv" % a)); NB = voices.load(W / ("with-%s-%s.tsv" % (a, b))) if a != b else voices.load(W / ("notes-%s-0.40.tsv" % a))
def joined(N):                                   # the same joining as in A for the notes of B
    o = []
    for g, (r, m) in enumerate(mem.items()):
        q = []
        for k, d, p in m:
            for t, s in N.get(k, ()):
                x = (t - d, s - p)
                if not any(abs(x[0] - y[0]) < .06 and x[1] == y[1] for y in q): q.append(x)
        o += [(t, g, s) for t, s in q]
    return sorted(o)
A = sorted((t, g, s) for g, r in enumerate(mem) for t, s in V[r]); B = joined(NB)
def run(B, lab, n=100):
    T = Target([x[0] for x in B], [x[1] for x in B], [x[2] for x in B], factors()); ok = tot = 0
    for s in np.arange(0, 180 - w / 2, w):
        q = [x for x in A if s <= x[0] < s + w]
        if len(q) < 8 or len({x[1:] for x in q}) < 3: continue
        t = np.array([x[0] - s for x in q]); g = np.array([x[1] for x in q]); p = np.array([x[2] for x in q]); v = T.best(t, g, p, True); m = []
        for _ in range(n): i = rg.permutation(len(q)); m.append(T.best(t, g[i], p[i]))
        good = v[0] >= .5 * len(q) and v[0] >= 8 and v[0] > max(m); ok += good; tot += 1
        print("%s %s in %s %4.0f s: notes %3d (labels %2d), best %3d (%.2f), time x%.3f, step %+d, from %.2f s; exchanged middle %d highest %d%s" % (lab, a, b, s, len(q), len({x[1:] for x in q}), v[0], v[0] / len(q), v[1], v[2], v[3], np.median(m), max(m), "  ALIKE" if good else ""), flush=True)
    print("%s %s in %s: %d of %d windows alike; notes of the voices in B %d" % (lab, a, b, ok, tot, len(B)), flush=True)
if len(B) < 8: print("too few notes of", a, "in", b, len(B)); sys.exit()
run(B, "forwards"); e = max(x[0] for x in B); run(sorted((e - t, g, s) for t, g, s in B), "B reversed", 30)
