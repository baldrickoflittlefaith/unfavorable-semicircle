"""fold.py OUT : misfit on known places not used in the fit, for free taps of several lengths and for every filter. No time byte is solved."""
import sys; from line import *; from variants import VAR, make; OUT = sys.argv[1]
G1 = load(OUT, gap=1.); C1 = load(OUT, True, gap=1.)
def common(K, S, D, keep, c2=0., cub=False):
    """misfit on the same places for every variant: all records, at least 1.0 value from a cut-off"""
    g = C1 if cub else G1; z = g.Z; g.Z = z-c2*(z-128)**2/1e4; r = np.median(resid(K, S, g, keep)); g.Z = z; return r
if __name__ == "__main__":
    D = load(OUT); a = [FOLD, FOLD]; b = [~FOLD, ~FOLD]
    for L in (8, 12, 16, 24, 32, 40, 48, 56, 64):
        r = [np.median(resid(*FIR(L).fit(D, k, D.w), D, ~k[0])) for k in (a, b)]; q = [np.median(resid(*FIR(L).fit(D, k, D.w), D, k[0])) for k in (a, b)]; o = [common(*FIR(L).fit(D, k, D.w), D, ~k[0]) for k in (a, b)]; print("free taps to %2d: misfit where not fitted %.3f %.3f, mean %.3f (where fitted %.3f %.3f); same places for all %.3f %.3f, mean %.3f" % (L, *r, np.mean(r), *q, *o, np.mean(o)), flush=True)
    for v in VAR:
        D, m = make(v, OUT); r = []; o = []
        for k in (a, b): K, S = m.fit(D, k, D.w); D2 = D; Z = D.Z; D.Z = Z-getattr(m, "c2", 0.)*(Z-128)**2/1e4; r.append(np.median(resid(K, S, D, ~k[0]))); D.Z = Z; o.append(common(K, S, D, ~k[0], getattr(m, "c2", 0.), v == "B13"))
        print("%-4s %-34s misfit where not fitted %.3f %.3f, mean %.3f; same places for all %.3f %.3f, mean %.3f" % (v, VAR[v], *r, np.mean(r), *o, np.mean(o)), flush=True)
