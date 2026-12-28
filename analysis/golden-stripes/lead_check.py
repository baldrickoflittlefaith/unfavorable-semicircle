"""The lead's own check of the flip and the steps. python3 -B analysis/golden-stripes/lead_check.py PICS.npz > analysis/golden-stripes/lead_check.txt"""
import sys, numpy as np
z = np.load(sys.argv[1]); G = z["GOLDEN-2022"].astype(int); D = z["DUAL"].astype(float)
y, x = np.meshgrid(np.arange(173, 365, 2), np.arange(387, 769, 2), indexing="ij"); C = np.array([(128,0,0),(95,96,32),(255,1,1),(192,127,64)])
p = G[y, x]; d = abs(p[..., None, :] - C).max(-1); k = np.where(d.min(-1) <= 6, d.argmin(-1), -1); lit = k >= 0
print("lit pixels of the four colours:", lit.sum(), [int((k == i).sum()) for i in range(4)])
def score(q):
    r, g, b = q[..., 0], q[..., 1], q[..., 2]; m = np.where(g < 160, -1, 2 * (g >= 224) + (b + (g - r) / 2 >= 160)); return (m == k)[lit].mean(), m
s, m = score(D[y, 1152 - x]); print("rule on DUAL flipped: %.4f; not flipped: %.4f" % (s, score(D[y, x])[0]))
o = [score(D[(y + t) % 769, 1152 - x])[0] for t in range(1, 769) if t not in (768,)]; print("flipped, moved up or down: best %.4f, middle %.4f" % (max(o), np.median(o)))
print("flipped about a different column:", {t: round(float(score(D[y, np.clip(1152 + t - x, 0, 768)])[0]), 4) for t in (-20, -5, -2, -1, 0, 1, 2, 5, 20)})
hue = np.isin(k, (1, 3)); g = D[y, 1152 - x]; e = lambda q: abs(np.corrcoef((q[..., 2] + (q[..., 1] - q[..., 0]) / 2)[lit], hue[lit])[0, 1])
w = lambda q: np.mean([abs(np.corrcoef((q[i, :, 2] + (q[i, :, 1] - q[i, :, 0]) / 2)[lit[i]], hue[i][lit[i]])[0, 1]) for i in range(len(q)) if lit[i].sum() > 60 and .1 < hue[i][lit[i]].mean() < .9 and np.std((q[i, :, 2] + (q[i, :, 1] - q[i, :, 0]) / 2)[lit[i]]) > 0])
print("inside single rows, how well DUAL tells olive or orange from red (0 to 1): flipped %.3f, not flipped %.3f" % (w(g), w(D[y, x])))
