"""decide.py OUT MODE [NAMES] : byte 5 and byte 6 of the time from every method, against the known bytes. MODE A (free taps; NAMES = lengths), B (filters), sim. Prints field bytes and scores only."""
import sys; from line import *; from variants import VAR, make
from scipy.stats import t as student
CAND = {"17 March 2017": [(159, 210)], "April 2016": [(160, 209), (161, 209)], "June 2015": [(161, 208)]}
ALL = [np.ones(len(X), bool)]*2
def known(kind, a): return np.array([FX[kind][a+5], FX[kind][a+6]], float)
def errors(D, mapof, base, lev, corr, lst):
    o = []
    for kind, p in lst: K, S = mapof(away(p)); I, E, M, w = pool(D, K, S, base, kind, p, FX[kind][p+1], lev, corr); o.append(mean(E, M, w)-known(kind, p-6))
    return np.array(o)
def judge(est, C, nm):
    """est: byte 5 and 6; C: errors of the high controls (n x 2)"""
    out = []; ok = {}
    for mode in ("mean taken off", "not taken off"):
        mu = C.mean(0) if mode == "mean taken off" else np.zeros(2); e = est-mu; dev = C-mu; R = {}
        cov = dev.T@dev/(len(C)-(1 if mode == "mean taken off" else 0)); ci = np.linalg.inv(cov)
        near = {k: min(v, key=lambda c: (e-c)@ci@(e-c)) for k, v in CAND.items()}; dist = {k: float(np.sqrt((e-c)@ci@(e-c))) for k, c in near.items()}; rank = sorted(dist, key=dist.get)
        s = []; u0 = np.array(near[rank[0]], float)
        for k in rank[1:]:
            u = np.array(near[k])-u0; pos = (e-u0)@u/(u@u); er = np.sqrt((((dev@u)/(u@u))**2).sum()/(len(C)-(1 if mode == "mean taken off" else 0))); s.append((k, (1-pos)/er, pos/er))
        u = np.array([-1., 1.]); tt = -((e-np.array([160., 209.]))@u)/2; ter = np.sqrt((((dev@u)/2)**2).sum()/(len(C)-(1 if mode == "mean taken off" else 0)))
        named = dist[rank[0]] <= 2 and all(q[1] >= 3 for q in s); out.append("   %-15s byte 5 %.2f byte 6 %.2f; t %+.2f +- %.2f; %s; rivals away along their line: %s%s" % (mode, *e, tt, ter, ", ".join("%s %s %.1f" % (k, near[k], dist[k]) for k in rank), ", ".join("%s %.1f" % (q[0], q[1]) for q in s), "; NAMED" if named else ""))
    print("%s\n%s" % (nm, "\n".join(out)), flush=True)
def run(D, mapof, nm, lev=False, corrf=lambda: 0., low=False):
    K, S = mapof(ALL); corr = corrf(); base = bases(D, K, S, lev, corr); T = []; MM = []; line = []
    H = errors(D, mapof, base, lev, corr, HIGH)
    for kind, a, lb in ((0, 22, "head"), (0, 136, "list"), (1, 22, "head S"), (1, 136, "list S")):
        I, E, M, w = pool(D, K, S, base, kind, a, 1, lev, corr); m = mean(E, M, w); b = boot(D, I, E, M, w).std(0); line.append("%s %.2f+-%.2f %.2f+-%.2f" % (lb, m[0], b[0], m[1], b[1])); T.append((E, M, w)); MM.append(m)
    al = mean(*[np.concatenate(q) for q in zip(*T)]); one = (MM[0]+MM[1])/2      # two places of AppReadiness, equal votes
    print("== %s\n   by place (byte 5, byte 6; S: SettingSync): %s; all records %.2f %.2f" % (nm, "; ".join(line), *al)); print("   high controls, error of byte 5, 6: mean %s spread %s; along the line, t: mean %+.2f spread %.2f, largest %.2f" % (H.mean(0).round(2), H.std(0, ddof=1).round(2), ((H[:, 0]-H[:, 1])/2).mean(), ((H[:, 0]-H[:, 1])/2).std(ddof=1), abs((H[:, 0]-H[:, 1])/2).max()))
    print("   each:", " ".join("%s%d(%d):%+.2f,%+.2f" % ("aS"[k], p, FX[k][p], *h) for (k, p), h in zip(HIGH, H)))
    if low: L = errors(D, mapof, base, lev, corr, LOWC); print("   low controls: mean %s spread %s; along the line %.2f" % (L.mean(0).round(2), L.std(0, ddof=1).round(2), ((L[:, 0]-L[:, 1])/2).std(ddof=1)))
    judge(one, H, "   verdict, both places of AppReadiness"); judge(al, H, "   verdict, all records of both logs"); np.savez(OUT+"/res_%s.npz" % nm.split()[0], one=one, al=al, H=H, MM=np.array(MM))
if __name__ == "__main__":
    OUT, MODE = sys.argv[1:3]; N = sys.argv[3:]
    if MODE == "A":
        for L in map(int, N):
            D = load(OUT); f = FIR(L)
            for nm, keep in (("fold1", FOLD), ("fold2", ~FOLD), ("both", ALL[0])):
                mapof = lambda k: f.fit(D, [keep & k[0], keep & k[1]], D.w); run(D, mapof, "A%d%s free taps to %d, fitted on %s" % (L, nm, L, {"fold1": "list and name", "fold2": "number and channel", "both": "all known places"}[nm]))
    if MODE == "B":
        for v in N or VAR: D, m = make(v, OUT); run(D, lambda k: m.fit(D, k, D.w), "%s %s" % (v, VAR[v]), v == "B10", lambda: getattr(m, "c2", 0.), v == "B3")
