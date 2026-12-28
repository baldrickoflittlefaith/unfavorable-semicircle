"""entry_numbers.py GROUPS.pkl STRANDS.pkl POINTS.tsv PUB.pkl OUT.pkl : step 2. Entry numbers (low and high byte) at every FindInBlueprintManager in HOLDOUT and in every sound of BELT and RATE. Prints numbers, spreads and counts only."""
import sys, pickle, warnings, numpy as np
warnings.simplefilter("ignore")
KN = np.r_[[np.nan]*8, 0, 23, 0, 0, 0, [ord(c) for c in "FindInBlueprintManager"], 0]+1; OK = np.isfinite(KN); OK[5:8] = 1; KN[5:8] = 1        # 36 bytes: number 4, flags 4 (first left free: 0 in version 4.7, 8 from 4.8), kind 1, length 4, name 22, end 1
def find(o, lim=.93):
    "places of the frame in a row of moving values: (place, likeness, gain, level, low, high, 3rd, 4th)"
    n = len(o)-len(KN)+1; R = []
    if n < 1: return R
    k = KN[OK]; kc = k-k.mean(); V = np.lib.stride_tricks.sliding_window_view(o, len(KN)); X = V[:, OK]; g = np.isfinite(X).all(1); Xc = X-X.mean(1, keepdims=True); r = np.where(g, (Xc@kc)/np.sqrt((Xc**2).sum(1)*(kc@kc)), 0)
    for i in np.flatnonzero(r >= lim):
        if r[i] < r[max(0, i-3):i+4].max(): continue
        q = V[i]; x = q[OK]; b = (x-x.mean())@kc/((x-x.mean())**2).sum(); a = k.mean()-b*x.mean(); z = a+b*q; R.append((int(i), float(r[i]), float(b), float(a), *[float(v)-1 for v in z[:5]]))
    return R
def holdout(f):
    "HOLDOUT's index stretches as rows of moving values: list of (first point, values)"
    P = np.array([float(l.split("\t")[1]) for l in open(f) if l[0].isdigit()]); return P
if __name__ == "__main__":
    A, _, _ = pickle.load(open(sys.argv[1], "rb")); T = pickle.load(open(sys.argv[2], "rb")); P = holdout(sys.argv[3]); out = {}
    print("HOLDOUT, frames at", end=" ")
    for par in (0, 1):
        for x in find(P[par::2], .85): print("\n  point %d parity %d likeness %.3f gain %.2f level %.0f | number bytes %.0f %.0f %.0f %.0f | flag %.0f" % (2*x[0]+par, par, *x[1:]), end=""); out.setdefault("H", []).append((par, *x))
    print(); tot = 0
    for i, x in enumerate(A):
        o = x["o"]/np.quantile(x["o"], .99); out["A%d" % i] = find(o)
    for i, s in enumerate(T):
        m = np.nanmedian(s["M"], 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); o = m[p::2]; out["S%d" % i] = find(o); r = out["S%d" % i]
        print("strand %2d, %2d playings, %5d bytes, frames %3d" % (i, len(s["M"]), len(o), len(r)), end="")
        if r: r = np.array(r); print(" | gain %.0f..%.0f | low bytes %s | high %.1f +- %.1f, 3rd %.1f, 4th %.1f, flag %.1f" % (*np.quantile(r[:, 2], [.1, .9]), " ".join("%.0f" % v for v in r[:12, 4]), r[:, 5].mean(), r[:, 5].std()/np.sqrt(len(r)), r[:, 6].mean(), r[:, 7].mean(), r[:, 8].mean()))
        else: print()
    pickle.dump(out, open(sys.argv[5], "wb"))
