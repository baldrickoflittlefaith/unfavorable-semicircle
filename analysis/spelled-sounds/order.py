"""order.py ROW.npz ... : is the row of pieces a loop, bars of music, chance, or a text?  (marks in CHECKS.txt)"""
import sys, numpy as np
rng = np.random.default_rng(4)
def H2(s): p = np.unique(s, return_counts=True)[1]/len(s); j = np.unique(s[:-1]*100000+s[1:], return_counts=True)[1]/(len(s)-1); h = lambda q: -(q*np.log2(q)).sum(); return h(j)-h(p), h(p)
for f in sys.argv[1:]:
    z = np.load(f); s = z["seq"]; g = s[s >= 0]; n = len(g); u = np.bincount(g); D = np.arange(1, min(201, n//2)); same = lambda r: np.array([np.mean((r[d:] == r[:-d])[(r[d:] >= 0) & (r[:-d] >= 0)]) if ((r[d:] >= 0) & (r[:-d] >= 0)).any() else 0 for d in D]); v = same(s); q = []
    for _ in range(200): r = s.copy(); r[s >= 0] = rng.permutation(g); q.append(same(r))
    q = np.array(q); sd = q.std(0)+1e-9; zr = (v-q.mean(0))/sd; hi = ((q-q.mean(0))/sd).max(); o = np.argsort(-zr)[:12]; h, h1 = H2(g); hs = [H2(rng.permutation(g))[0] for _ in range(200)]; big = np.sort(u)[::-1]
    print("%s: %d pieces of %.4f s, %d kinds, twice or more %d, commonest %s; bits a piece %.2f, after the one before %.2f (shuffled %.2f, lowest %.2f); equal pieces at a distance: best %s; highest of the shuffles z %.1f" % (f.split("/")[-1], n, z["B"], (u > 0).sum(), (u > 1).sum(), np.round(big[:5]/n, 3), h1, h, np.mean(hs), min(hs), ", ".join("%d (%.2f, z %.0f)" % (D[i], v[i], zr[i]) for i in o), hi))
