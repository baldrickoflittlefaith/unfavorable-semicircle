"""Second, separate check of where the 16 surplus colours lie. Lines at 45 degrees run through BROTHER, so a row and the row k below it are alike when slid by exactly k (joins.txt). Read across ONE join, the slide
shows how many colours too many stand there. Prediction to be tested (lead_check.txt): none at joins 0-1 to 15-16, one at 16-17 to 30-31.     python -B -I surplus.py > surplus.txt"""
import re, sys; from pathlib import Path; import numpy as np
P = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(P / "analysis/pictures-study"), str(Path(__file__).resolve().parent)]
from layout import blocks
g = []
for v in blocks(): w = np.log1p(v.sum(1)); w = np.minimum(w, np.quantile(w, .97)); g.append(w - np.convolve(w, np.ones(41) / 41, "same"))
D = range(-3, 5); S = np.zeros((31, len(D)))
for i, (a, b) in enumerate(zip(g, g[1:])):
    h = np.concatenate([a, b]); e = len(a)
    for k in range(1, 13):
        for j, d in enumerate(D):
            for sign in (-1, 1):   # both 45 degree directions; the row below, one colour more for every surplus colour between
                L = 512 * k + sign * k + d; s = np.arange(e - L, e); s = s[(s >= 0) & (s + L < len(h))]; S[i, j] += np.corrcoef(h[s], h[s + L])[0, 1] / 24
print("join, likeness with -3 .. 4 colours too many at it, best")
for i in range(31): print("%2d-%2d" % (i, i + 1), S[i].round(3), D[int(S[i].argmax())])
for n, r in (("0-1 to 14-15", range(15)), ("15-16", [15]), ("16-17 to 30-31", range(16, 31))): m = S[list(r)].mean(0); print(n, "mean", m.round(3), "best", D[int(m.argmax())], "| joins that prefer 1 to 0:", int((S[list(r), 4] > S[list(r), 3]).sum()), "of", len(r))
print("\nFirst or last colour of 16 to 31?  Left edge against right edge with no slide, when the whole picture starts 0, 1, 2 ... colours later (this moves the cut between the columns); all rows | rows of videos 0-15 | rows of 16-31")
V = blocks(); c = lambda a, b: round(float(np.corrcoef(a, b)[0, 1]), 3)
for n, x in (("first dropped", np.concatenate([v[1:] if i > 15 else v for i, v in enumerate(V)])), ("last dropped", np.concatenate([v[:-1] if i > 15 else v for i, v in enumerate(V)]))):
    for o in range(-4, 5): q = np.log1p(np.roll(x, -o, 0).sum(1)).reshape(512, 512); print("%-14s start %+d" % (n, o), c(q[:, 0], q[:, -1]), "|", c(q[:255, 0], q[:255, -1]), "|", c(q[257:, 0], q[257:, -1]), "| top-bottom, slides 0 1 2 3:", [c(q[-1], np.roll(q[0], k)) for k in range(4)])
