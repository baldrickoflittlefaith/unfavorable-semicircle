"""Is a list of colours a list of corners, or only a gradient? Two measures of every list of colours held.
From the project folder: nice PYTHON -B analysis/3d-page/v2/gradient.py > analysis/3d-page/v2/gradient.txt   (numpy, Pillow, matplotlib)
  smooth   the typical (middle) distance from one entry to the next, as a share of that between two entries picked at random. 1: no gradient. Small: a gradient, whatever made it.
  returns  the score of analysis/3d-page/return_test.py, read from its results: in groups of six, how near the 4th entry is to the 3rd and the 6th to the 1st, as a share of the other steps. 0: the corners return. 1: they do not.
No limit is set and nothing is chosen from the result; the two measures are only laid side by side. Lists with fewer than 6,000 frames are left out, as in return_test.py.
The control is a gradient calculated by this project: a smooth path through the colours, with the error of a video (0.7 levels a colour) and rounding.
Writes gradient.tsv and gradient.png."""
import re, sys
import numpy as np
sys.path[:0] = ["analysis/shorter-pages", "analysis/3d-page"]
from PIL import Image
from kit import *
D = "analysis/3d-page/v2/"; g = np.random.default_rng(0)

def smooth(P):
    P = P.astype(np.float32); lit = P.max(1) >= 25; step = np.linalg.norm(np.diff(P, axis=0), axis=1)[lit[1:] & lit[:-1]]; Q = P[lit]
    far = np.linalg.norm(Q[g.integers(0, len(Q), 200000)] - Q[g.integers(0, len(Q), 200000)], axis=1)
    return step.mean() / far.mean()
def returns(P):   # as score() in return_test.py
    P = P.reshape(-1, 3).astype(np.int16); out = []
    for s in range(6):
        q = P[s:s + (len(P) - s) // 6 * 6].reshape(-1, 6, 3); q = q[(q.max(2) >= 25).all(1)]; d = lambda a, b: np.linalg.norm((q[:, a] - q[:, b]).astype(np.float32), axis=1).mean()
        n = (d(0, 1) + d(1, 2) + d(3, 4) + d(4, 5)) / 4; out.append(max(d(2, 3), d(0, 5)) / n)
    return min(out)

rows = []
for l in open("analysis/3d-page/return_test.txt"):
    m = re.match(r"(\d+\.\d+)  (\S+/\S+)\s", l)
    if m: P = np.fromfile(f"viewer/composites/{m[2]}.rgb", np.uint8, count=3600000); rows.append((m[2], smooth(P[:len(P) // 3 * 3].reshape(-1, 3)), float(m[1])))
T = np.asarray(Image.open("sources/community-wiki/docs/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44]; A = T[T[:, 3] > 0][:, :3]
B = T[:, :3].copy(); B[T[:, 3] == 0] = 0; rows.append(("clips/point", smooth(A), returns(B)))
t = np.arange(120000)[:, None]; path = 128 + 80 * np.sin(t * np.array([[.011, .0137, .0171]]) + [0, 1, 2]); C = (path + g.normal(0, .7, path.shape)).round().clip(0, 255).astype(np.uint8); rows.append(("control/smooth path", smooth(C), returns(C)))
rows.sort(key=lambda r: r[2])
with open(D + "gradient.tsv", "w") as f: print("list\tsmooth\treturns", file=f); [print("%s\t%.4f\t%.3f" % r, file=f) for r in rows]
print(len(rows), "lists, the control included")
known = ("cullet", "point", "stem", "locus", "root", "dual", "fend", "slim", "breadth", "diagonal", "moth", "fond")
other = [r for r in rows if not any(k in r[0] for k in known) and not r[0].startswith("control")]
print("lists without a known list of corners:", len(other), "| returns: lowest %.3f" % min(r[2] for r in other), "| smooth under 0.05:", sum(r[1] < .05 for r in other), "under 0.2:", sum(r[1] < .2 for r in other))
for r in rows:
    if r[1] < .2 or r[2] < .95 or r[0].startswith("control"): print("%-28s smooth %.4f   returns %.3f" % r)

# the drawing: 12 entries of CULLET and 12 of the calculated gradient, joined in the order sent; below, all lists
# CULLET's two faces are the first pair after frame 184,320 whose repeated corners agree exactly, whose sides are 3 levels or longer and which do not lie edge-on to each other
al = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(float); gr = path[3000:3012]
for at in range(184320, len(al) - 12, 6):
    cu = al[at:at + 12]; e = lambda a, b: np.linalg.norm(cu[a] - cu[b]); w = np.linalg.svd(cu - cu.mean(0))[1]
    if max(e(2, 3), e(0, 5), e(8, 9), e(6, 11)) == 0 and min(e(0, 1), e(1, 2), e(3, 4), e(4, 5), e(6, 7), e(7, 8), e(9, 10), e(10, 11)) >= 3 and w[1] > .5 * w[0] and w[2] < .35 * w[1]: break
seen = lambda y, p: np.array([[np.cos(y), 0, np.sin(y)], [np.sin(p) * np.sin(y), np.cos(p), -np.sin(p) * np.cos(y)]])
im, d = sheet(1330)
def panel(x0, P, title, sub, V, steps, names):
    words(d, x0, 42, title, INK, 38); words(d, x0, 84, sub, DIM, 34); d.rectangle([x0, 100, x0 + 488, 520], outline="#3a3a38")
    q = P @ V.T; q = q - (q.max(0) + q.min(0)) / 2; s = min(360 / np.ptp(q[:, 0]), 280 / np.ptp(q[:, 1])); X = np.stack([x0 + 244 + q[:, 0] * s, 310 - q[:, 1] * s], 1)
    for a, b, c in steps: d.line([*X[a], *X[b]], fill=c, width=6)
    for i, t, dx, dy in names: d.ellipse([X[i][0] - 10, X[i][1] - 10, X[i][0] + 10, X[i][1] + 10], fill=INK); words(d, X[i][0] + dx, X[i][1] + dy, t, INK, 34, "mm")
q = np.linalg.svd(cu - cu.mean(0))[2][:2]
print("CULLET, frames %d to %d (%.1f s):" % (at, at + 11, at / 30), cu.astype(int).tolist())
panel(6, cu, "CULLET", "12 entries: they return", q, [(i, i + 1, ORANGE if i < 5 else DIM if i == 5 else BLUE) for i in range(11)], [(0, "1", -34, 0)])
panel(506, gr, "A gradient (control)", "12 entries: they go on", np.linalg.svd(gr - gr.mean(0))[2][:2], [(i, i + 1, ORANGE if i < 5 else DIM if i == 5 else BLUE) for i in range(11)], [(0, "1", 0, 40), (5, "6", 0, 40), (11, "12", 0, 40)])
L, R, T0, B0 = 90, 985, 690, 1220; lx = lambda v: L + (np.log10(max(v, .002)) + 2.699) / 2.75 * (R - L); ly = lambda v: B0 - v / 3.4 * (B0 - T0)
words(d, 6, 590, "158 lists: do the entries return?", INK, 38); words(d, 6, 636, "Below: yes. Above 1: no", DIM, 34)
for v in (0, 1, 2, 3): d.line([L, ly(v), R, ly(v)], fill="#2c2c2a", width=2); words(d, 40, ly(v), str(v), DIM, 34, "mm")
kind = lambda n: ORANGE if n.split("/")[1].split("-")[0] in ("cullet", "point", "stem", "locus") else BLUE if any(k in n for k in known) else INK if n.startswith("control") else "#8a8a88"
gone = 0
for n, s, r in rows:
    if r > 3.4: gone += 1; continue
    k = 11 if kind(n) in (ORANGE, INK) else 8; d.ellipse([lx(s) - k, ly(r) - k, lx(s) + k, ly(r) + k], fill=kind(n))
by = {n: (lx(s), ly(r)) for n, s, r in rows}
for n, t, dx, dy in (("clips/point", "POINT", -80, -6), ("one-offs/cullet", "CULLET", 90, -6), ("one-offs/stem", "STEM, LOCUS", 130, 34), ("series/moth-9", "MOTH", 0, 46), ("control/smooth path", "control", -88, 0), ("series/slim-1", "SLIM", -22, 44)): words(d, by[n][0] + dx, by[n][1] + dy, t, kind(n), 34, "mm")
words(d, L, 1300, "strong gradient", DIM, 34); words(d, R, 1300, "no gradient", DIM, 34, "rs"); print("lists above the drawing:", gone)
im.save(D + "gradient.png", optimize=True)
