"""The lead's own check. Run from the project folder: python3 -B analysis/woven-halves/lead_check.py PICS.npz > analysis/woven-halves/lead_check.txt"""
import sys, numpy as np
z = np.load(sys.argv[1]); a = z["JALVINSACH"].astype(int)[4:]; r = np.random.default_rng(0)
for n, h in (("even", a[0::2]), ("odd", a[1::2])):
    p = h.reshape(-1, 3); p = p[p.max(1) > 40]; end = lambda q: ((q <= 12) | (q >= 243)).sum(1)
    s = np.stack([r.permutation(p[:, c]) for c in range(3)], 1); s = s[s.max(1) > 40]
    near = [(np.abs(p - v) <= 12).mean() for v in (0, 100, 255)]
    diag = lambda q: ((np.ptp(q, axis=1) <= 12) & (end(q) == 0)).mean()
    print(f"JALVINSACH {n} rows, {len(p)} lit: on an edge {(end(p)==2).mean():.3f} (shuffled {(end(s)==2).mean():.3f}), diagonal {diag(p):.3f} ({diag(s):.3f}), channels near 0/100/255 {near[0]:.2f} {near[1]:.2f} {near[2]:.2f}")
f = z["FOND"].astype(float)[30:220]; m = f.max(2, keepdims=True); hue = f / np.maximum(m, 1); ok = m[..., 0] > 40
sd = np.array([np.median(np.abs(hue[ok[:, c], c] - np.median(hue[ok[:, c], c], 0)).max(1)) for c in range(200)])
print("FOND: how far a pixel's hue is from its column's usual hue (0 to 1), column by column. Columns with one steady hue (<0.05):", int((sd < .05).sum()), "of 200; the rest have a median of", round(float(np.median(sd[sd >= .05])), 2))
