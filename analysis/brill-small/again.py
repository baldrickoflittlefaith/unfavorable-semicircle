"""Part 5d again, without the beat of the enlargement.  python3 -B analysis/brill-small/again.py"""
import sys; sys.path.insert(0, "analysis/brill-small")
from model import *; from lib import luma
g = luma(np.asarray(Image.open("analysis/brill-small/view-907x905.png")).astype(float)); rng = np.random.default_rng(3)
for n, A, w, d in (("columns", g, 907, 93), ("rows", g.T, 905, 95)):
    u = lambda v: clean(v, False)[0]; q = u(profile(A)); t = np.arange(len(q)) + 1; fr = np.arange(1 / 40, 1 / 2.1, .0002); E = np.exp(-2j * np.pi * np.outer(fr, t))
    known = np.array([j / 16 for j in range(1, 9)] + [abs((a * d / w + b * 125 / w + c / 4 + .5) % 1 - .5) for a in range(-5, 6) for b in range(-4, 5) for c in range(-2, 3)]); free = abs(fr[:, None] - known).min(1) > .0015
    for f in known: X = np.stack([np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)], 1); q = q - X @ np.linalg.lstsq(X, q, rcond=None)[0]
    q /= np.sqrt((q ** 2).sum()); s = abs(E @ q); top = max(abs(E[free] @ rng.permutation(q)).max() for _ in range(200)); i = np.where(free)[0][s[free].argmax()]; h = [abs(E[i, a:b] @ q[a:b]) / np.sqrt((q[a:b] ** 2).sum()) for a, b in ((0, len(q) // 2), (len(q) // 2, len(q)))]
    print("%-8s %.0f%% of the periods free; highest %.1f at %.3f px (random orders: %.1f), halves %.1f %.1f  %s" % (n, 100 * free.mean(), s[i], 1 / fr[i], top, *h, "FOUND" if s[i] > top and min(h) >= 3 else "nothing"))
