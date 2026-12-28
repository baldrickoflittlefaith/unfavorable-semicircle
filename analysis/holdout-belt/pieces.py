"""pieces.py GROUPS.pkl STRANDS.pkl POINTS.tsv PUB.pkl : step 6. Free bytes of each piece of HOLDOUT in BELT/RATE and in public indexes. Numbers only."""
import sys, pickle, warnings, numpy as np
from overlay import lay, streams, sounds
from compare_numbers import frames
warnings.simplefilter("ignore"); PC = [("E1", "E", 0, 780), ("E3", "E", 1697, 2640), ("E4", "E", 4392, 4700), ("O1", "O", 0, 660), ("O3", "O", 2623, 2947)]
sg = lambda b: np.where(b+1 > 127, b+1-256, b+1).astype(float)
def places(h, o, th=.85):
    d, N, r = lay(h, o, 150); R = []
    for j in np.argsort(-r*np.sqrt(N)):
        if r[j] < th: 
            if r[j]*np.sqrt(N[j]) < th*np.sqrt(150): break
            continue
        if all(abs(int(d[j])-x[0]) > 3 for x in R): R.append((int(d[j]), int(N[j]), float(r[j])))
        if len(R) >= 12: break
    return R
def cut(h, o, d):
    "o under every byte of h"
    e = np.full(len(h), np.nan); a, b = max(0, -d), min(len(h), len(o)-d); 
    if b > a: e[a:b] = o[a+d:b+d]
    return e
def fit(x, y, fix):
    "y brought to the height of x on the fixed bytes"
    g = np.isfinite(x) & np.isfinite(y) & fix; k = np.polyfit(y[g], x[g], 1); return k[0]*y+k[1]
wrap = lambda e: (e+128) % 256-128
if __name__ == "__main__":
    L = sounds(*sys.argv[1:3]); P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[3]) if l[0].isdigit()]); S = streams(P); D = pickle.load(open(sys.argv[4], "rb")); U = [sg(np.frombuffer(d[1], "u1").astype(int)) for d in D]; rng = np.random.default_rng(4)
    for nm, st, a, b in PC:
        h = S[st][a:b]; fam = []
        for u in U:
            q = places(h, u)
            if q: d, N, r = max(q, key=lambda x: x[2]*np.sqrt(x[1])); fam.append((r, N, cut(h, u, d)))
        fam = [f for f in fam if f[1] >= .6*np.isfinite(h).sum()]
        print("\n%s: %d bytes read; public indexes that fit: %d" % (nm, np.isfinite(h).sum(), len(fam)), end="")
        if len(fam) < 10: print(" - too few to compare free bytes; places in BELT/RATE at 0.85:", sum(len(places(h, o)) for k, (t, o) in L.items())); continue
        F = np.array([f[2] for f in fam]); med = np.nanmedian(F, 0); sp = np.nanmean(abs(wrap(F-med)), 0); free = (sp > 6) & np.isfinite(h); fix = sp < 1; hh = fit(med, h, fix); m0 = np.nanmean
        print("; free bytes %d, fixed %d; error of HOLDOUT on the fixed bytes %.1f" % (free.sum(), (fix & np.isfinite(h)).sum(), np.nanstd((hh-med)[fix])))
        def score(x, y):
            g = free & np.isfinite(x) & np.isfinite(y)
            if g.sum() < 20: return None
            return np.corrcoef(x[g], y[g])[0, 1], float(np.median(abs(wrap(x-y)[g]))), int(g.sum())
        pub = np.array([s for s in (score(hh, f) for f in F) if s]); T, W = [], []
        for _ in range(200):
            i, j = rng.choice(len(F), 2, replace=False); x = F[i]+rng.normal(0, 10, len(h)); s = score(x, F[i]+rng.normal(0, 5, len(h))); w = score(x, F[j]+rng.normal(0, 5, len(h)))
            if s: T.append(s)
            if w: W.append(w)
        if len(pub) < 10 or len(T) < 20:
            print("   too few free bytes; places in BELT/RATE at 0.85:", sum(len(places(h, o)) for k, (t, o) in L.items())); continue
        T, W = np.array(T), np.array(W); q99 = np.quantile(pub[:, 0], .99); lo = np.quantile(T[:, 0], .1)
        print("   likeness on free bytes | HOLDOUT on public: middle %.2f, 99 %% %.2f, best %.2f | planted true: lowest tenth %.2f, middle %.2f | planted other: middle %.2f, 99 %% %.2f; share over both limits: true %.0f %%, other %.1f %%" % (np.median(pub[:, 0]), q99, pub[:, 0].max(), lo, np.median(T[:, 0]), np.median(W[:, 0]), np.quantile(W[:, 0], .99), 100*np.mean(T[:, 0] > max(lo, np.quantile(W[:, 0], .99))), 100*np.mean(W[:, 0] > lo)))
        R = []; HF = frames(h, .9)[0]
        for k, (t, o) in L.items():
            for d, N, r in places(h, o):
                y = fit(med, cut(h, o, d), fix); s = score(hh, y)
                if not s: continue
                G = frames(o)[0]; e = [wrap(p[1]-g[1]) for p in HF for g in G if g[0]-p[0] == d]; R.append((*s, k, t, d, N, r, float(np.median(e)) if e else np.nan, float(np.std(e)/np.sqrt(len(e))) if len(e) > 1 else np.nan, len(e)))
        R.sort(reverse=True); sg1 = [x for x in R if x[3][0] == "A"]; print("   places in BELT/RATE: %d in single sounds, %d in strands; middle likeness on free bytes %.2f; over the public 99 %%: %d; over the planted lowest tenth: %d" % (len(sg1), len(R)-len(sg1), np.median([x[0] for x in R]) if R else np.nan, sum(x[0] > q99 for x in sg1), sum(x[0] > lo for x in sg1)))
        if R: print("   public indexes as good as the best place in BELT/RATE on the free bytes: %d of %d" % ((pub[:, 0] >= R[0][0]).sum(), len(pub)))
        for x in R[:7]: print("     free %.2f (middle distance %.0f, %d bytes) %s %s distance %d, whole %.2f over %d; entry numbers differ by %.0f +- %.0f (%d frames)" % (*x[:3], x[3], x[4], x[5], x[7], x[6], *x[8:]))
