"""gaps.py WORK : step 7. Numbers only."""
import sys, pickle, warnings, collections, numpy as np
warnings.simplefilter("ignore"); W = sys.argv[1]; S = 130.; rng = np.random.default_rng(4); GAP = collections.Counter(); POS = collections.Counter(); X = []; rows = []
for n, s in enumerate(pickle.load(open(f"{W}/strands.pkl", "rb"))):
    M = s["M"]; m = np.nanmedian(M, 0)*S; p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); o = m[p::2]; f = np.isfinite(o); u = np.where(f, o, 0)
    if n not in (9, 30, 31, 51):
        b = (o > 24) & f; e = np.flatnonzero(np.diff(np.r_[False, b, False].astype(int))); T = [(a, z) for a, z in zip(e[::2], e[1::2]) if z-a >= 4]
        for (a, z), (a2, z2) in zip(T[:-1], T[1:]):
            g = a2-z
            if not f[a:z2].all() or g > 40: continue
            GAP[g] += 1; h = o[z:a2]
            if g == 5: POS[int(h.argmax())+1] += 1; X.append((n, len(M), z2-a2, h[1], h[[0, 2, 3, 4]].mean(), h[[0, 2, 3, 4]].std()))
    v = o[f]
    if len(v) > 700: r = [float(np.corrcoef(v[:-d], v[d:])[0, 1]) for d in range(56, 81)]; rows.append((r[12], n, int(np.argmax(r))+56, max(r), float(np.median(r)), len(v)))
t = sum(GAP.values()); print("7a gaps between strings:", t, "| share of each size:", {k: round(v/t, 3) for k, v in sorted(GAP.items())[:14]}); print("   gap of 5: place of the highest value:", dict(POS))
X = np.array(X)
for tag, k in (("all", X[:, 1] > 0), ("3 playings and more", X[:, 1] >= 3)):
    k = k & (X[:, 2] < 32); L, v, z = X[k, 2], X[k, 3], X[k, 4]; y = v-z; g = np.polyfit(L, y, 1); d = y-(L+1); q = (d**2).sum(); sh = min(((y-(rng.permutation(L)+1))**2).sum() for _ in range(2000)); print(f"7b {tag}: {k.sum()} strings under 32 letters, r {np.corrcoef(L, y)[0,1]:+.2f}, slope {g[0]:.2f}, at 0 {g[1]:+.1f}; value less (letters+1): middle {np.median(d):+.1f}, spread {1.4826*np.median(abs(d-np.median(d))):.1f}; mean square {q/k.sum():.0f}, best of 2,000 exchanges {sh/k.sum():.0f}")
    for a in (5, 6, 7, 8, 10, 11, 12, 15, 16, 22): j = L == a; print(f"     {a} letters: {j.sum()} strings, value {np.median(y[j]) if j.any() else 0:.1f}")
print("7c rows of 68 places: likeness at 68, strand, best of 56 to 80 and its likeness, middle, places"); [print("   ", tuple(round(q, 2) for q in r)) for r in sorted(rows)[::-1][:12]]
