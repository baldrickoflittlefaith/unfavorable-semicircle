"""order.py OUT : byte 4 of the time (7.16 minutes a step) against the record number, pooled (filter B6). Can byte 5 change inside the log?"""
import sys; from line import *; from variants import make; from decide import ALL; OUT = sys.argv[1]
D, m = make("B6", OUT); K, S = m.fit(D, ALL, D.w); base = bases(D, K, S)
def est(I, E, M, w): return mean(E, M, w)
for kind, nm in ((0, "AppReadiness"), (1, "SettingSync")):
    I = np.flatnonzero(D.T == kind); lo = base[I, 8-A]; hi = np.round(base[I, 9-A]); num = lo+256*hi; good = (hi <= 1) & (abs(base[I, 9-A]-hi) < .8)
    R = []
    for a in (16, 130):
        o = []
        for i in I:
            j = np.arange(max(a-40, -45), a+48)-A; fr = ~HELD[kind][j]; fr |= (j+A >= a) & (j+A < a+8); fr &= j+A != a+7; o.append(solve(K, S, D.Z[i], D.near[i], base[i], j[fr], (a+4-A, a+5-A), {a+7: 1})[1:])
        R.append((np.array([q[0] for q in o]), np.array([q[1] for q in o]), D.w[I]/np.maximum([q[2] for q in o], .5)**2))
    E, M, w = (np.concatenate(q) for q in zip(*R)); n2 = np.r_[num, num]; g2 = np.r_[good, good]; id2 = np.r_[I, I]; print("%s: byte 4 over all records %.2f; records with a clear number under 512: %d" % (nm, mean(E, M, w)[0], good.sum())); rng = np.random.default_rng(1)
    ed = np.quantile(num[good], np.linspace(0, 1, 7)); 
    for a, b in zip(ed, ed[1:]):
        s = g2 & (n2 >= a) & (n2 <= b); q = [mean(E[s], M[s], w[s]*np.bincount(rng.integers(0, D.n, D.n), minlength=D.n)[D.g[id2[s]]]) for _ in range(200)]; m_ = mean(E[s], M[s], w[s]); print("   numbers %3.0f to %3.0f: byte 4 %.2f +- %.2f, byte 5 %.2f +- %.2f" % (a, b, m_[0], np.std(q, 0)[0], m_[1], np.std(q, 0)[1]))
    v = M[:, 0, 0]*w; v = v*g2; 
    def slope(ww): x = n2-(ww*n2).sum()/ww.sum(); return (ww*x*np.clip(E[:, 0], 65, 90)).sum()/(ww*x*x).sum()
    bs = [slope(v*np.bincount(rng.integers(0, D.n, D.n), minlength=D.n)[D.g[id2]]) for _ in range(500)]; print("   slope of byte 4 (kept to 65 to 90): %+.2f +- %.2f per 100 records" % (100*slope(v), 100*np.std(bs))); e = E[g2 & (M[:, 0, 0] > np.median(M[:, 0, 0])), 0]; print("   single records, better half: byte 4 percentiles 2, 10, 50, 90, 98:", np.percentile(e, [2, 10, 50, 90, 98]).round(1))
