"""copies.py: BRINE 12, two blocks of equal rows of 432 and 256 bytes. Are they copies of one piece of program code? 64-bit code reaches a fixed place by a distance counted from where it stands. In copies R bytes apart that distance falls by exactly R a copy:
 low byte: step -R modulo 256 (432: +80; 256: 0). Next byte: -R/256 a copy (432: -1.6875; 256: -1). Everything else stays the same. Nothing is fitted.
For every place in the row and every step from 0 to 255: evenness of (value - step x row number) on the circle of 256. Control: rows in shuffled order, and the wrong length's prediction."""
import glob, numpy as np
from confirm import load, level, rows, limits, SR
F = sorted(glob.glob("brine/BRINE 12-*"))[0]; L, R = load(F, "L", 0, 14), load(F, "R", 0, 14); y = level(L-.594*R, 2, 2450); rng = np.random.default_rng(12)
for a, b, n in ((2, 8.7, 432), (9, 10.3, 256)):
    T = n/5000; i, q = limits(y, T, n, a+.3, b-.3, 0); g = np.flatnonzero(q > .6); z = y[int(i[g[0]]*SR):int((i[g[-1]]+T)*SR)+50]
    ph = max(np.arange(20)/20/5000, key=lambda p: rows(z, T, n, p).mean(0).std()); M = rows(z, T, n, ph); lo, hi = np.percentile(y, [.3, 99.7]); B = (M-lo)/(hi-lo)*255; B = B[1:-1]; k = np.arange(len(B)); print(f"rows of {n}: {len(B)+2} alike, {i[g[0]]:.4f} to {i[g[-1]]+T:.4f} s ({i[g[0]]*5000:.0f} to {(i[g[-1]]+T)*5000:.0f} in values of 5,000 a second)")
    E = lambda B: np.abs(np.exp(2j*np.pi*(B[:, None, :]-k[:, None, None]*np.arange(256)[None, :, None])/256).mean(0)); e = E(B); s = e.argmax(0); ch = max(E(B[rng.permutation(len(B))])[8:249].max() for _ in range(20)); st = [c for c in range(n) if 8 <= s[c] < 249 and e[s[c], c] > ch]
    print(f"  low byte: places with a steady step other than about 0 (evenness over {ch:.2f}, the best of 20 shuffles): {len(st)}; their steps:", sorted((int(s[c]), int(c), round(float(e[s[c], c]), 2)) for c in st))
    sl = np.array([np.polyfit(k, B[:, c], 1)[0] for c in range(n)]); er = np.array([np.std(B[:, c]-np.polyval(np.polyfit(k, B[:, c], 1), k)) for c in range(n)])/np.sqrt((k-k.mean())@(k-k.mean())); w = [c for c in range(n) if abs(sl[c]) > 8*er[c] and er[c]*len(k) < 12]; sh = [np.polyfit(rng.permutation(k), B[:, c], 1)[0]/er[c] for c in range(n)]
    print(f"  slow bytes: {len(w)} places rise or fall steadily (over 8 standard errors; shuffled at most {max(map(abs, sh)):.1f}); fall a row:", [(int(c), round(float(sl[c]), 3), round(float(er[c]), 3)) for c in w]); print("  spread of the other places:", round(float(np.median(B.std(0))), 1), "of 255")
