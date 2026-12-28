"""table68.py WORK : step 7d, and the shape of the gap of 14. Numbers only."""
import sys, pickle, warnings, numpy as np
from scipy.ndimage import median_filter
warnings.simplefilter("ignore"); W = sys.argv[1]; N = 10; OUT = []; G14 = []
for n, s in enumerate(pickle.load(open(f"{W}/strands.pkl", "rb"))):
    m = np.nanmedian(s["M"], 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); o = m[p::2]*130; f = np.isfinite(o); u = np.where(f, o, 0)
    b = (u > 24) & f; e = np.flatnonzero(np.diff(np.r_[False, b, False].astype(int))); T = [(a, z) for a, z in zip(e[::2], e[1::2]) if z-a >= 4]
    for (a, z), (a2, z2) in zip(T[:-1], T[1:]):
        if a2-z == 14 and f[z:a2].all(): G14.append((len(s["M"]), z2-a2, z-a, *u[z:a2]))
    if n in (9, 30, 31, 51): continue
    for R in range(60, 77):
        for a in range(0, len(u)-N*R-8, 34):
            if not f[a:a+N*R+8].all(): continue
            w = u[a:a+N*R+8]; q = np.quantile(np.abs(w), .995); Q = w[:N*R].reshape(N, R)
            for sc in (127/q, 120/q, 112/q):
                V = np.c_[Q, np.r_[Q[1:, :8], w[None, N*R:N*R+8]]]*sc
                for d in (3, 4, 5, 6, 7):
                    S_, P_ = V[:, :R], V[:, d:R+d]; r = (P_[1:]-P_[:-1]-S_[:-1]+128) % 256-128; er = np.median(np.abs(r), 0); md = lambda x: np.median(np.abs(x-np.median(x, 0)), 0); ok = (md(S_) > 20) & (md(P_) > 20) & (np.median(np.abs(S_), 0) > 20)      # both columns must move
                    if ok.any(): j = int(np.where(ok, er, 999).argmin()); OUT.append((float(er[j]), R, d, n, a, j, float((np.abs(r[:, j]) < 20).mean())))
OUT.sort(); print("7d: windows tried", len(OUT)); best = {}
for x in OUT: best.setdefault((x[1], x[2]), x)
print("best pair of columns for rows of R places and position d after the size: middle error, R, d, strand, place, column, share of steps within 20"); [print("  ", x) for x in sorted(best.values())[:12]]; print("   68 and 4:", best.get((68, 4)))
c = {}
for x in OUT:
    if x[0] < 12 and x[6] >= .85: c[x[1], x[2]] = c.get((x[1], x[2]), 0)+1
print("   windows with error under 12 and 85% of the steps within 20:", sorted(c.items(), key=lambda q: -q[1])[:8])
G = np.array(G14); k = G[:, 0] >= 3; print("gap of 14:", len(G), "| length of the string after it: 22 letters in", round(float((G[:, 1] == 22).mean()), 2), "| before it, commonest", np.bincount(G[:, 2].astype(int)).argsort()[::-1][:4]); print("   middle value at each of the 14 places, 3 playings and more:", np.round(np.median(G[k, 3:], 0), 0), "spread", np.round(1.48*np.median(abs(G[k, 3:]-np.median(G[k, 3:], 0)), 0), 0))
