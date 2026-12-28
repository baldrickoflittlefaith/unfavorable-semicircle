"""diag.py OUT : AFTER the verdicts. Why are +245 and +246 misread? How much of the wave is cut off beside each control and beside the time (filter B6). Field bytes only."""
import sys; from line import *; from variants import make; from decide import ALL, known; OUT = sys.argv[1]
D, m = make("B6", OUT); K, S = m.fit(D, ALL, D.w); base = bases(D, K, S)
def show(nm, kind, p, last, truth=None):
    I, E, M, w = pool(D, K, S, base, kind, p, last); x = (X > p-2.5) & (X < p+1.5); Z = D.Z[I][:, x]; e = mean(E, M, w); W = M*w[:, None, None]; tt = (E[:, 0]-E[:, 1])/2; r = "" if truth is None else " error %+.2f %+.2f," % tuple(e-truth)
    md = base[I]@K[x].T+S[x]; print("%-12s cut above %.2f, below %.2f of the wave beside it; model's highest %.0f;%s along the line: pooled %+.2f, median of records %+.2f (known: %s)" % (nm, (Z >= 250.5).mean(), (Z <= 2).mean(), np.median(md.max(1)), r, (e[0]-e[1])/2-((-24.5) if truth is None else (truth[0]-truth[1])/2), np.median(tt)-((-24.5) if truth is None else (truth[0]-truth[1])/2), "0 is April" if truth is None else "0"))
for nm, k, p in (("head", 0, 22), ("list", 0, 136), ("head S", 1, 22), ("list S", 1, 136)): show(nm, k, p, 1)
for k, p in HIGH: show("%s+%d (%d,%d)" % ("AS"[k], p, FX[k][p-1], FX[k][p]), k, p, FX[k][p+1], known(k, p-6))
