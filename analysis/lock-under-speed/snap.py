"""snap.py : change 3 of CHECKS.txt. One pulse at snapped times? Exact times of every pulse, one waveform for all, and which even clocks allow the order of the gaps."""
from common import *
from itertools import product
X = dec(LOCK, 2, 0, 62); y = bp(X[:, 1], 15, 330); w = 10400; T0 = np.array([1270656, 1283048, 1294608, 1365640, 1377208, 1389592, 1401152, 1459800, 1472192, 1483752, 1554784, 1566344, 1577912])
def place(ref, i, h=(0, w)):
    a = ref[h[0]:h[1]]; z = np.arange(-60, 61); c = np.array([cor(a, y[i+u-w//2+h[0]:i+u-w//2+h[1]]) for u in z]); m = int(np.clip(c.argmax(), 1, len(z)-2)); return i+z[m]+.5*(c[m-1]-c[m+1])/(c[m-1]-2*c[m]+c[m+1]), c[m]
T = T0.astype(float)
for it in range(5): ref = np.mean([y[int(round(t))-w//2:int(round(t))+w//2] for t in T], 0); S = [place(ref, int(round(t))) for t in T]; T = np.array([s[0] for s in S])
H = np.array([[place(ref, int(round(t)), h)[0] for t in T] for h in ((0, w//2), (w//2, w))]); print("likeness to the mean pulse", np.round([s[1] for s in S], 3)); print("times", np.round(T, 1)); print("first half less second half of the pulse, samples", np.round(H[0]-H[1], 0))
pz = np.array([next(k for k, (p, q) in enumerate(PAUSES) if p < t < q) for t in T]); g = np.diff(T); ins = np.diff(pz) == 0; print("gaps inside pauses", np.round(g[ins], 1)); a = g[ins & (g < 12000)]; b = g[ins & (g > 12000)]; print(f"short {a.mean():.1f} +- {a.std(ddof=1):.1f} (n={len(a)}), long {b.mean():.1f} +- {b.std(ddof=1):.1f} (n={len(b)}), difference {b.mean()-a.mean():.1f}")
s, l = a.mean(), b.mean(); cross = g[~ins]; fits = [min(((abs(c-(m*s+n*l)), m, n) for m in range(12) for n in range(12))) for c in cross]; print("gaps across a letter:", np.round(cross, 1), "= (error, short, long):", [(round(float(e), 1), m, n) for e, m, n in fits])
print("s and l from all:", np.round(np.linalg.lstsq(np.array([[1, 0] if x < 12000 else [0, 1] for x in g[ins]]+[[m, n] for e, m, n in fits], float), np.r_[g[ins], cross], rcond=None)[0], 2), "| short/14, long/15:", round(s/14, 2), round(l/15, 2))
# (b) foretell
def wave(R, n):   # least squares of one waveform, 12,400 long, at all pulse times (pulses may overlap), at 1,000 a second
    pass
D = 48; yd = y[::D]; n = 12400//D; allT = []
per = [];  # all pulses, those cut by a pause's edge too: continue the known gaps by trying short and long
for k, (p, q) in enumerate(PAUSES):
    t = list(T[pz == k]); allT.append(t)
def design(k, t): p, q = PAUSES[k][0]//D+5, PAUSES[k][1]//D-5; A = np.zeros((q-p, n)); i = np.arange(p, q); 
def lay(k, t, W):
    p, q = PAUSES[k][0]//D+5, PAUSES[k][1]//D-5; i = np.arange(p, q)*D; o = np.zeros(len(i))
    for u in t: f = (i-u)/D+n//2; o += np.interp(f, np.arange(n), W, left=0, right=0)
    return o
def build(ks, times):
    A = []; v = []
    for k in ks:
        p, q = PAUSES[k][0]//D+5, PAUSES[k][1]//D-5; i = np.arange(p, q)*D; M = np.zeros((len(i), n))
        for u in times[k]:
            f = (i-u)/D+n//2; j = np.floor(f).astype(int); ok = (j >= 0) & (j < n-1); r = np.flatnonzero(ok); M[r, j[ok]] += 1-(f-j)[ok]; M[r, j[ok]+1] += (f-j)[ok]
        A.append(M); v.append(yd[p:q])
    A = np.vstack(A); v = np.concatenate(v); return np.linalg.solve(A.T@A+.02*np.eye(n), A.T@v)
times = [];
for k in range(4):
    t = allT[k]; best = None; full = build(range(4), allT)
    for e0, e1 in product((s, l), repeat=2):
        tt = [t[0]-e0]+t+[t[-1]+e1]; c = cor(lay(k, tt, full), yd[PAUSES[k][0]//D+5:PAUSES[k][1]//D-5]); best = max(best or (0,), (c, tt, "S" if e0 == s else "L", "S" if e1 == s else "L"), key=lambda z: z[0])
    times.append(best[1]); print(f"pause {k+1}: gap before the first and after the last whole pulse: {best[2]}, {best[3]} (likeness {best[0]:.3f})")
for k in range(4): W_ = build([j for j in range(4) if j != k], times); print(f"one pulse, from the other pauses, laid on pause {k+1}: {cor(lay(k, times[k], W_), yd[PAUSES[k][0]//D+5:PAUSES[k][1]//D-5]):.3f}")
np.save(W+"pulse.npy", build(range(4), times)); np.save(W+"times.npy", np.array([u for t in times for u in t])); np.save(W+"pulsetimes.npy", T)
# (c) which even clocks: n-th pulse on grid place ceil(n*c/u + ph), S = m grid steps and L = m+1; only the ORDER is used
u = l-s; idx = np.r_[0, np.cumsum([1 if i else m+n_ for i, (m, n_) in zip(ins, [(0, 0)]*0+[None]*0)]) if 0 else 0]
seq = []; ci = 0
for i, gg in zip(ins, g):
    if i: seq.append((1, int(gg > 12000)))
    else: e, m, n_ = fits[ci]; ci += 1; seq.append((m+n_, n_))
N = np.r_[0, np.cumsum([a for a, b in seq])]; K = np.r_[0, np.cumsum([b for a, b in seq])]; print("pulse number", N.tolist(), "long gaps so far", K.tolist())
fr = np.arange(.2, .45, .00005); ph = np.arange(0, 1, .002); ok = np.array([(np.floor(N[:, None]*f+ph[None])-np.floor(ph)[None] == K[:, None]).all(0).any() for f in fr]); 
if ok.any(): lo, hi = fr[ok].min(), fr[ok].max(); print(f"even clock allowed for shares of long gaps {lo:.4f} to {hi:.4f} = clock of {s+lo*u:.1f} to {s+hi*u:.1f} samples; 11,815.4 needs {(OWN-s)/u:.4f}, a third {(1/3):.4f} (the loop: {s+u/3:.1f})")
else: print("no even clock allows this order")
rng = np.random.default_rng(1); q = K[-1]/N[-1]; c = 0
for _ in range(20000):
    z = np.zeros(N[-1], int); z[rng.choice(N[-1], K[-1], replace=False)] = 1; kk = np.r_[0, np.cumsum(z)][N]; c += int(any((np.floor(N*f+p)-np.floor(p) == kk).all() for f in (q-.02, q-.01, q, q+.01, q+.02) for p in np.arange(0, 1, .1)))
print("orders by chance, same number of long gaps, that an even clock allows:", c, "of 20,000")
