"""Controls b (repeated) and c of CHECKS.txt: noise that wanders slowly, put in by us; and the pieces with the largest side differences."""
from lib import *; M, L, Rr = pieces(); STEP = 101529; n = STEP*100; m = M.shape[1]; rest = [i for i in range(100) if i not in KNOWN]; blocks = [[k-1 for k in r] for r in RUNS]+[[i] for i in rest]
rp = np.random.default_rng(5); perms = [rp.permutation(100) for _ in range(10000)]; a_, b_ = np.array(JOIN).T
def cutb(x, a, b): q = np.arange(len(x)//2+1)*R/len(x); return sf.irfft(np.where((q >= a) & (q < b), sf.rfft(x), 0), len(x))
def floor(a, b): return np.median([np.quantile(np.sqrt((cutb(x, a, b)[:m//441*441].reshape(-1, 441)**2).mean(1)), .2) for x in M])
def run(seed, db, tau, bands):
    r = np.random.default_rng(seed); order = [i for b in r.permutation(len(blocks)) for i in blocks[b]]; t = np.arange(n//4410+2); y = np.zeros(n, np.float32)
    for a, b in bands:
        w = cutb(r.standard_normal(n), a, b); k = np.exp(-.1/tau); e = r.standard_normal(len(t)); u = np.zeros(len(t)); u[0] = e[0]
        for i in range(1, len(t)): u[i] = k*u[i-1]+np.sqrt(1-k*k)*e[i]
        u = (u-u.mean())/u.std(); y += (w/w.std()*floor(a, b)*10**(db*np.interp(np.arange(n), t*4410, u)/20)).astype(np.float32)
    X = M.copy()
    for i, j in enumerate(order): X[j] += y[i*STEP+1024:i*STEP+1024+m]
    A = np.array([[feats(x[c])["N"] for x in X] for c in (slice(0, SEG), slice(m-SEG, None))]); A /= A.reshape(200, -1).std(0); D = dist(A[1], A[0]); K = np.stack([np.searchsorted(np.sort(np.where(np.arange(100) == i, np.inf, D[i])), D[i], "right") for i in range(100)])
    k = K[a_, b_]; v = np.log(k).mean(); return np.median(k), (k <= 5).sum(), np.mean([np.log(K[q[a_], q[b_]]).mean() <= v for q in perms])
for n_, tau, bands, dbs in (("b: one level, 10 s", 10, [(420, 4000)], (1, 3, 6)), ("c: four levels, 60 s", 60, [(420, 750), (750, 1200), (1200, 2200), (2200, 4000)], (3, 6))):
    for db in dbs: o = np.array([run(100+s, db, tau, bands) for s in range(10)]); print(f"{n_}, wander {db} dB, group N: median rank {o[:, 0].tolist()}, first 5 of 22 {o[:, 1].astype(int).tolist()} | FOUND in {((o[:, 0] <= 10) & (o[:, 1] >= 8)).sum()} of 10, better than luck in {(o[:, 2] <= .002).sum()} of 10", flush=True)
print("== side differences, whole piece, 60 to 4,000 Hz: share of the right not predicted by the left, in %; left over right in dB"); o = []
for j in range(100): l, r = cutb(L[j], 60, 4000), cutb(Rr[j], 60, 4000); g = (l@r)/(l@l); o.append((100*((r-g*l)**2).sum()/(r@r), j+1, 10*np.log10((l@l)/(r@r))))
o.sort(reverse=True); print("largest:", [(k, round(e, 2), round(d, 2)) for e, k, d in o[:14]], "| middle", round(o[50][0], 3)); print("largest of the 27 known:", [(k, round(e, 2)) for e, k, d in o if k-1 in KNOWN][:4])
