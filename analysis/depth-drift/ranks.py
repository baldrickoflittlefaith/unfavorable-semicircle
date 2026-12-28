"""Steps 1 and 2 of CHECKS.txt: drift in the known runs, ranks of the known neighbours, controls."""
from lib import *; rng = np.random.default_rng(1); M, L, Rr = pieces(); T = table(M, L, Rr); G = list(T); IX = {}
for r in RUNS:
    for i, a in enumerate(r):
        for b in r[i+1:]: IX.setdefault(r.index(b)-i, []).append((a-1, b-1))
off = ~np.eye(100, dtype=bool)
def same(D): D["SUM"] = sum(D[g]/D[g][off].mean() for g in G if g in D)/len([g for g in G if g in D]); return D
print("== 1. drift: mean squared difference divided by that of all pairs. 1 = no memory. In brackets: share of random orders as low")
DS = same({g: (dist(T[g][0], T[g][0])+dist(T[g][1], T[g][1]))/2 for g in G}); DH = same({g: dist(T[g][0], T[g][1]) for g in G}); perms = [rng.permutation(100) for _ in range(10000)]
for g in DS:
    D = DS[g]/DS[g][off].mean(); o = []
    for d in (1, 2, 3, 5): a, b = np.array(IX[d]).T; v = D[a, b].mean(); p = np.mean([D[q[a], q[b]].mean() <= v for q in perms]); o.append(f"{d} apart ({len(a)}): {v:.2f} ({p:.3f})")
    H = DH[g]; print(f"{g:4s}", "own halves %.2f |" % (np.diag(H).mean()/H[off].mean()), " | ".join(o))
print("one value at a time, one place apart / own halves:"); 
for g in G:
    o = []
    for c in range(T[g].shape[2]): u = dist(T[g][0][:, [c]], T[g][0][:, [c]])+dist(T[g][1][:, [c]], T[g][1][:, [c]]); h = dist(T[g][0][:, [c]], T[g][1][:, [c]]); a, b = np.array(JOIN).T; o.append(f"{u[a, b].mean()/u[off].mean():.2f}/{np.diag(h).mean()/h[off].mean():.2f}")
    print(f"  {g}", " ".join(o))
def rank(D, js, own=False):
    """D[a,b] small = alike. rank of b among all but a (or all, own); ties against"""
    o = []
    for a, b in js: v = D[a].copy(); v[a] = v[a] if own else np.inf; o.append(int((v <= D[a, b]).sum()))
    return np.array(o)
def tell(n, D, js=JOIN):
    k = rank(D, js); v = np.log(k).mean(); a, b = np.array(js).T; allr = np.stack([rank(D, [(i, j) for j in range(100) if j != i]) if False else np.searchsorted(np.sort(np.where(np.arange(100) == i, np.inf, D[i])), D[i], "right") for i in range(100)])
    p = np.mean([np.log(allr[q[a], q[b]]).mean() <= v for q in perms]); bk = rank(D.T, [(y, x) for x, y in js]); ok = np.median(k) <= 10 and (k <= 5).sum() >= 8
    print(f"{n:34s} next: median {np.median(k):5.1f}, first 5: {(k <= 5).sum():2d}, first: {(k == 1).sum():2d} of {len(k)}, mean log rank {v:.2f}, random orders as low {p:.4f} | previous: median {np.median(bk):5.1f}, first 5: {(bk <= 5).sum():2d}{'  FOUND' if ok else ''}"); return k
def ends(T): return same({g: dist(T[g][1], T[g][0]) for g in T})
print("== 2. ranks of the 22 known neighbours among 99. Luck: median 50, first 5: 1.1, mean log rank about 3.6"); D = ends(T)
for g in D: k = tell("end against start, "+g, D[g]); print("     ", k.tolist())
D = same({g: dist(T[g][2], T[g][2]) for g in G})
for g in D: tell("whole pieces, "+g, D[g])
print("== control a: first half against the second halves of all 100, rank of the own half"); D = same({g: dist(T[g][0], T[g][1]) for g in G})
for g in D: k = rank(D[g], [(i, i) for i in range(100)], True); print(f"{g:4s} median {np.median(k):.1f} of 100, first 5: {(k <= 5).sum()}, first: {(k == 1).sum()} of 100 (luck 50, 5, 1)")
print("== control b: a wandering noise put in by us, 420 to 4,000 Hz, time constant 10 s"); rest = [i for i in range(100) if i not in KNOWN]; blocks = [[k-1 for k in r] for r in RUNS]+[[i] for i in rest]; order = [i for b in rng.permutation(len(blocks)) for i in blocks[b]]; STEP = 101529; n = STEP*100
w = rng.standard_normal(n); F = sf.rfft(w); q = np.arange(len(F))*R/n; F[(q < 420) | (q > 4000)] = 0; w = sf.irfft(F, n); w /= w.std()
fl = np.median([np.sqrt((sf.irfft(np.where((lambda g: (g > 420) & (g < 4000))(np.arange(M.shape[1]//2+1)*R/M.shape[1]), sf.rfft(m), 0), M.shape[1])[:M.shape[1]//441*441].reshape(-1, 441)**2).mean(1)) for m in M], axis=0); fl = np.quantile(fl, .2)
t = np.arange(n//4410+1); a = np.exp(-.1/10); u = np.zeros(len(t)); e = rng.standard_normal(len(t))
for i in range(1, len(t)): u[i] = a*u[i-1]+np.sqrt(1-a*a)*e[i]
u = (u-u.mean())/u.std(); u = np.interp(np.arange(n), t*4410, u)
for db in (1, 3, 6):
    y = w*fl*10**(db*u/20); X = M.copy()
    for i, j in enumerate(order): X[j] += y[i*STEP+1024:i*STEP+1024+M.shape[1]]
    D = ends(table(X)); [tell(f"wander of {db} dB, {g}", D[g]) for g in ("N", "SUM")]
