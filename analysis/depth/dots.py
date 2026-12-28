"""Check G: the odd pixels. python3 -I dots.py LONG_CLIPS.npz"""
import sys, numpy as np
z = np.load(sys.argv[1]); d = z["dots"]; P = len(z["pic_colour"]); bg = z["pic_colour"].astype(int)
black = bg.max(1) <= 5; white = bg.min(1) >= 250
# merge dots that touch: keep the strongest
strong = np.abs(d[:, 3:] - bg[d[:, 0]]).max(1); keep = []; by = {}
for i in np.argsort(-strong): 
    p, x, y = d[i, :3]; L = by.setdefault(int(p), [])
    if all(abs(x-a) > 1 or abs(y-b) > 1 for a, b in L): L.append((x, y)); keep.append(i)
d = d[np.sort(keep)]; strong = strong[np.sort(keep)]; k = np.bincount(d[:, 0], minlength=P)
print("pictures", P, "| dots each, 0 to 20:", np.bincount(k, minlength=21)[:21].tolist()); print("  on black:", np.bincount(k[black], minlength=16)[:16].tolist(), "\n  on white:", np.bincount(k[white], minlength=16)[:16].tolist())
s = (strong > 60) & black[d[:, 0]]      # black pictures only: on white, YouTube's coding speckles the square
print('black pictures', black.sum())
x, y = d[s, 1], d[s, 2]; ins = (x >= 0) & (x < 50) & (y >= 0) & (y < 50); print("strong dots", s.sum(), "inside the 50 x 50 square", ins.sum(), "x range", x.min(), x.max(), "y range", y.min(), y.max())
h = np.bincount((y[ins] // 5) * 10 + x[ins] // 5, minlength=100); e = ins.sum() / 100; print("10 x 10 blocks: chi-square %.0f for 99 (luck: 73 to 128), fewest %d most %d, even would be %.0f" % (((h - e)**2 / e).sum(), h.min(), h.max(), e))
q = d[s][ins]; pl = q[:, 2] * 50 + q[:, 1]; o = np.argsort(pl, kind="stable"); pic = q[o, 0].astype(np.int64); cut = np.flatnonzero(np.diff(pl[o])) + 1; prs = []
for g in np.split(pic, cut):
    g = np.unique(g); a, b = np.triu_indices(len(g), 1); prs.append(g[a] * P + g[b])
u, c = np.unique(np.concatenate(prs), return_counts=True)
print("pairs of pictures sharing 1, 2, 3 ... places:", np.bincount(c)[1:].tolist(), "| 5 or more:", [(int(v // P), int(v % P), int(n)) for v, n in zip(u[c >= 5], c[c >= 5])][:20])
v = d[s & black[d[:, 0]], 3:]; g = v.max(1); print("dot colours on black: brightest channel, share per 32 levels:", (np.bincount(np.minimum(g, 255) // 32, minlength=8) / len(g)).round(3).tolist(), "| grey (channels within 25):", round(float(((v.max(1) - v.min(1)) <= 25).mean()), 3))
