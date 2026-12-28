"""overlay.py GROUPS.pkl STRANDS.pkl POINTS.tsv OUT.pkl : step 1. HOLDOUT's two lists (E, O) at every distance on every sound and strand of BELT and RATE; likeness of the WHOLE overlap, 150 index bytes or more. Control: HOLDOUT backwards. Numbers only."""
import sys, pickle, warnings, numpy as np
from scipy.fft import rfft, irfft, next_fast_len
warnings.simplefilter("ignore"); MIN = 150
def streams(P): return {"E": P[58:9480:2], "O": P[185:6080:2]}
def lay(h, o, mn=MIN):
    "whole-overlap likeness at each distance d (value i of h on value i+d of o); returns d, n, r"
    n = next_fast_len(len(h)+len(o), real=True); a = np.isfinite(h); b = np.isfinite(o); H = np.where(a, h-np.nanmean(h), 0); O = np.where(b, o-np.nanmean(o), 0); F = [rfft(x.astype(float), n).conj() for x in (a, H, H*H)]; G = [rfft(x.astype(float), n) for x in (b, O, O*O)]; c = lambda i, j: irfft(F[i]*G[j], n)
    N = np.round(c(0, 0)); sh = c(1, 0); so = c(0, 1); xy = c(1, 1); hh = c(2, 0); oo = c(0, 2); ok = N >= mn; M = np.maximum(N, 1); r = np.where(ok, (xy-sh*so/M)/np.sqrt(np.maximum((hh-sh*sh/M)*(oo-so*so/M), 1e-6)), 0); d = np.arange(n); d[d >= len(o)] -= n; return d, N.astype(int), r
def quarters(h, o, d):
    i = np.arange(max(0, -d), min(len(h), len(o)-d)); x, y = h[i], o[i+d]; g = np.isfinite(x) & np.isfinite(y); x, y = x[g], y[g]; return [float(np.corrcoef(p, q)[0, 1]) for p, q in zip(np.array_split(x, 4), np.array_split(y, 4))]
def sounds(fa, fs):
    A, _, _ = pickle.load(open(fa, "rb")); T = pickle.load(open(fs, "rb")); L = {}
    for i, x in enumerate(A): L["A%d" % i] = (x["track"], x["o"]/np.quantile(x["o"], .99))
    for i, s in enumerate(T): m = np.nanmedian(s["M"], 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); L["S%d" % i] = ("strand", m[p::2])
    return L
if __name__ == "__main__":
    L = sounds(sys.argv[1], sys.argv[2]); P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[3]) if l[0].isdigit()]); S = streams(P); out = []
    for nm, h in S.items():
        for w, q in (("forwards", h), ("backwards", h[::-1])):
            R = []
            for k, (t, o) in L.items():
                d, N, r = lay(q, o); j = np.argsort(-r*np.sqrt(N))[:3]; R += [(float(r[i]*np.sqrt(N[i])), float(r[i]), int(N[i]), int(d[i]), k, t) for i in j]
            R.sort(reverse=True); out += [(nm, w, *x) for x in R]; print("list", nm, w, "| best by likeness x root of overlap:")
            for x in R[:8]: print("   likeness %.2f over %4d bytes, distance %d, %s %s; quarters" % (x[1], x[2], x[3], x[4], x[5]), np.round(quarters(q, L[x[4]][1], x[3]), 2))
            print("   longest overlap at 0.85 or more:", max([x[2] for x in R if x[1] >= .85], default=0), "| highest likeness, overlap 300 or more: %.2f" % max([x[1] for x in R if x[2] >= 300], default=0))
    pickle.dump(out, open(sys.argv[4], "wb"))
