"""rule.py : is GOLDEN's way back per piece given by rounding a steady advance? Run: PYTHON -B rule.py"""
from unstretch import *
for t0 in (1400, 6000, 12000):
    x = read("GOLDEN", t0, 900)*128+128; c, z = phase(x, t0); q, e, sd = back(x, .31); g = (sd > 10) & (e < .05*sd+.3) & (q > 1072) & (q < 1148); v = q[g]; k = np.flatnonzero(g)
    print("%d s: well measured %d of %d" % (t0, g.sum(), len(q))); h, b = np.histogram(v, bins=np.arange(1072, 1149, .5)); print("  counts by half sample from 1090:", h[36:120].tolist())
    # whole samples of the older sound: lengths s that put the ways back on a grid
    S = np.arange(6, 25, .005); r = np.array([np.abs(np.exp(2j*np.pi*v/s).mean()) for s in S]); o = np.argsort(-r); u = []
    for i in o:
        if all(abs(S[i]-j) > .3 for j, _ in u): u.append((S[i], r[i]))
        if len(u) == 4: break
    print("  grid of the ways back:", " ".join("%.3f (%.2f)" % w for w in u)); lo = v < 1113; w = (v > 1100) & (v < 1125)
    p = lo[w].astype(float)-lo[w].mean(); fr = np.arange(0, .5, 1e-5); m = np.array([np.abs((p*np.exp(-2j*np.pi*f*k[w])).mean()) for f in fr])/p.std(); i = np.argsort(-m)[:5]; print("  share of the shorter way %.3f; order repeats with %s (luck about %.2f)" % (lo[w].mean(), " ".join("%.5f:%.2f" % (fr[j], m[j]) for j in i), 3/np.sqrt(w.sum())), flush=True)
