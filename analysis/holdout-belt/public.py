"""public.py GROUPS.pkl STRANDS.pkl POINTS.tsv OVERLAY.pkl PUB.pkl : controls b1, b2 and rows along the best distances. Numbers only."""
import sys, pickle, warnings, numpy as np
from overlay import lay, streams, sounds, quarters
warnings.simplefilter("ignore"); L = sounds(*sys.argv[1:3]); P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[3]) if l[0].isdigit()]); S = streams(P); V = pickle.load(open(sys.argv[4], "rb")); D = pickle.load(open(sys.argv[5], "rb"))
U = [np.frombuffer(d[1], "u1").astype(int) for d in D]; U = [np.where(u+1 > 127, u+1-256, u+1).astype(float) for u in U]; rng = np.random.default_rng(1)
def rows(h, o, d, L=60):
    r = []
    for i in range(max(0, -d)//L*L, min(len(h), len(o)-d), L):
        if i < 0 or i+d < 0: r.append(np.nan); continue
        x, y = h[i:i+L], o[i+d:i+d+L]; m = min(len(x), len(y)); x, y = x[:m], y[:m]; g = np.isfinite(x) & np.isfinite(y); r.append(np.corrcoef(x[g], y[g])[0, 1] if g.sum() >= 30 else np.nan)
    return np.array(r)
print("ROWS of 60 bytes along each distance with 6 rows or more at 0.85 (x100; . = no reading)"); seen = []
for nm, h in S.items():
    for k, (t, o) in L.items():
        d, N, r = lay(h, o, 150); T = []
        for j in np.flatnonzero(N >= 150):
            pass
        n = 60; C = []
        for i in range(0, len(h)-n, 60):                       # rows vote for a distance
            x = h[i:i+n]; g = np.isfinite(x)
            if g.sum() < 40 or len(o) < n: continue
            W = np.lib.stride_tricks.sliding_window_view(np.nan_to_num(o), n)[:, g]; q = x[g]-x[g].mean(); Z = W-W.mean(1, keepdims=True); c = Z@q/np.sqrt((Z**2).sum(1)*(q@q)+1e-9); C += [(int(p)-i) for p in np.flatnonzero(c >= .85)]
        u, m = np.unique(C, return_counts=True) if C else (np.array([]), np.array([]))
        for a, b in sorted(zip(m, u), reverse=True)[:2]:
            if a >= 6: z = rows(h, o, int(b)); s0 = max(0, -int(b))//60; seen.append((int(a), nm, k, t, int(b))); print("  %s %-4s %-6s distance %5d, %2d rows, first row %2d:" % (nm, k, t, b, a, s0), " ".join("." if not np.isfinite(v) else "%.0f" % (100*v) for v in z))
print("\nb1. best likeness of the same whole stretch: in BELT/RATE | in 1,387 public indexes (best, 2nd, 10th)")
for a, nm, k, t, d in sorted(seen, reverse=True)[:12]:
    h = S[nm]; o = L[k][1]; z = rows(h, o, d); g = np.flatnonzero(np.nan_to_num(z) >= .7); s0 = max(0, -d)//60; runs = np.split(g, np.flatnonzero(np.diff(g) > 2)+1); w = max(runs, key=len); i0, i1 = (s0+w[0])*60, (s0+w[-1]+1)*60; q = h[i0:i1]; e = o[max(0, i0+d):i1+d][:len(q)]; f = np.isfinite(q[:len(e)]) & np.isfinite(e); me = np.corrcoef(q[:len(e)][f], e[f])[0, 1]; b = []
    for u in U:
        dd, N, r = lay(q, u, max(150, int(.9*np.isfinite(q).sum()))); b.append(r.max())
    b = np.sort(b)[::-1]; print("  %s bytes %4d to %4d on %-4s %-6s %.2f | %.2f %.2f %.2f" % (nm, i0, i1, k, t, me, b[0], b[1], b[9]))
big = [i for i, u in enumerate(U) if len(u) > 5000]; Q = rng.choice(big, 300, replace=False); O = rng.choice(big, 100, replace=False); hit = tot = 0; B = []
for i in Q:
    a = rng.integers(0, len(U[i])-760); q = U[i][a:a+760]+rng.normal(0, 10, 760); m = 0
    for j in O:
        if i == j or U[i][8:3000].tobytes() == U[j][8:3000].tobytes(): continue
        _, _, r = lay(q, U[j]+rng.normal(0, 5, len(U[j])), 684); m = max(m, r.max()); tot += 1; hit += r.max() >= .85
    B.append(m)
print("\nb2. public pairs, 760 bytes: %d of %d pairs reach 0.85; best of 100 indexes for each stretch: middle %.2f, highest tenth %.2f, highest %.2f" % (hit, tot, np.median(B), np.quantile(B, .9), max(B)))
