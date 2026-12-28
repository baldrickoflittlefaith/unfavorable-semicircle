"""prefix.py WORK : step 6. Does a value before a string give its length? Numbers only."""
import sys, pickle, warnings, collections, numpy as np
warnings.simplefilter("ignore"); W = sys.argv[1]; S = 130.; rng = np.random.default_rng(4); R = []; seen = set()
for n, s in enumerate(pickle.load(open(f"{W}/strands.pkl", "rb"))):
    if n in (9, 30, 31, 51): continue
    M = s["M"]; m = np.nanmedian(M, 0)*S; p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); o = m[p::2]; c = m[1-p::2]; b = o > 24; b[~np.isfinite(o)] = False; e = np.flatnonzero(np.diff(np.r_[False, b, False].astype(int))); reads = len(M)
    for a, z in zip(e[::2], e[1::2]):
        l = z-a
        if l < 4 or l > 60 or a < 14 or z+2 >= min(len(o), len(c)) or not np.isfinite(o[a-13:z+2]).all(): continue
        i = a if p == 1 else a-1                                              # constant place just before o[a]: c[a] if the constant kind is the even one
        k = np.array([o[a-q] for q in range(1, 13)]+[c[i-q] for q in range(0, 12)]); R.append((n, l, reads, k))
L = np.array([r[1] for r in R]); K = np.array([r[3] for r in R]); q = np.array([r[2] for r in R]); print(len(R), "strings of 4 to 60 letters; commonest lengths", collections.Counter(L.tolist()).most_common(12))
for tag, k in (("all", q > 0), ("averaged strands (3 and more)", q >= 3)):
    def rob(x, y):
        "slope and correlation of the middle values for each length held by 3 strings or more"
        u = [v for v in np.unique(y) if (y == v).sum() >= 3]; a = np.array([np.median(x[y == v]) for v in u]); return np.polyfit(u, a, 1)[0], np.corrcoef(u, a)[0, 1], len(u)
    print(tag, int(k.sum()), "strings"); lk = L[k]; sh = rng.permutation(lk)
    for j in range(24): x = K[k, j]; g = np.polyfit(lk, x, 1)[0]; r = np.corrcoef(lk, x)[0, 1]; h = rob(x, lk); f = rob(x, sh); print(f"   {'moving' if j < 12 else 'constant'} place {j%12+1 if j < 12 else j-12} before: middle {np.median(x):6.1f}, spread {1.4826*np.median(abs(x-np.median(x))):5.1f} | one by one r {r:+.2f} slope {g:+.2f} | middles of {h[2]} lengths: r {h[1]:+.2f} slope {h[0]:+.2f} | shuffled r {f[1]:+.2f}")
