"""Draws compare.png (ten videos: the whole, and one short run of the list) and saves same-scale.model.json (nine videos at one scale, to turn).
nice python3 -B analysis/shapes-pages/figure.py      (from the project folder)"""
import sys; sys.path[:0] = ["tools"]
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import matplotlib; from matplotlib import font_manager
from model import save, points
V = "viewer/composites/"; rd = lambda p: np.fromfile(V + p + ".rgb", np.uint8).reshape(-1, 3).astype(float); g = np.random.default_rng(0); BG = (12, 12, 12)
def held(P, m, k=0): n = (len(P) - k) // m; return np.median(P[k:k + n * m].reshape(n, m, 3), 1)
mid = np.load("analysis/turned-shapes/stem-squares.npy")[:, :3] / 100      # middles of the squares: three rounds turned back and averaged
b1 = rd("series/breadth-1"); br = np.concatenate([rd("series/breadth-0"), b1]); st = rd("one-offs/stem"); L = [rd(f"series/locus-{i}") for i in range(16)]; A, B = rd("series/slim-0"), rd("series/slim-3")[5850:]; A = A[:len(B)]
a, e = A - A.mean(0), B - B.mean(0); u, w, vt = np.linalg.svd(e.T @ a); sl = (a + e @ (u @ vt)) / 2 + A.mean(0); cu = rd("one-offs/cullet"); du = np.concatenate([rd(f"series/dual-{i}") for i in range(10)])[::2]; ro = held(rd("one-offs/root"), 6, 1); mo = rd("series/moth-0"); go = rd("one-offs/golden")[:769 * 769].reshape(769, 769, 3)[:384, :384]; fe = held(rd("series/fend-10"), 3); l0 = held(L[0], 6, 1); l1 = held(L[1], 6, 1)
piece = np.concatenate([l0, l1]); q = cu[:len(cu) // 6 * 6].reshape(-1, 6, 3)[:, [0, 1, 2, 4]]; k = 40 * 64; k0 = len(b1) // 2 // 90 * 90
def lit(P, t=25): return P[P.max(1) >= t]
cells = [("BREADTH", br, b1[k0:k0 + 88], "path"), ("STEM", mid[7:], mid[23544:23544 + 256], "path"), ("LOCUS, one piece", lit(piece), lit(l0[40000:40300], 60), "path"), ("ROOT", lit(ro), lit(ro[60000:60300]), "path"), ("DUAL", du, du[200000:200300], "path"),
         ("FEND 10", lit(fe), lit(fe[8000:8300]), "path"), ("CULLET", q.mean(1), q[k:k + 64], "faces"), ("SLIM, averaged", sl, sl[5000:5060], "path"), ("MOTH", mo[:: 7], held(mo[:900000], 1)[300000:300000 + 54 * 297:54], "path"), ("GOLDEN, top left", lit(go.reshape(-1, 3)), lit(go[150]), "path")]
cm = matplotlib.colormaps["plasma"]; col = lambda t: (np.array(cm(.12 + .85 * np.asarray(t)))[..., :3] * 255)
S = 2; W, C, H, PAD, GAP = 1000 * S, 236 * S, 40 * S, 8 * S, 20 * S; rows = (len(cells) + 1) // 2; im = Image.new("RGB", (W, rows * (C + H + GAP) + PAD), BG); d = ImageDraw.Draw(im); font = ImageFont.truetype(font_manager.findfont("DejaVu Sans"), 27 * S)
ct, si, cp, sp = np.cos(-.6), np.sin(-.6), np.cos(.38), np.sin(.38); VIEW = np.array([[ct, 0, si], [si * sp, cp, -ct * sp], [-si * cp, sp, ct * cp]])      # right, up, towards the reader
def square(P): c = (np.percentile(P, .2, 0) + np.percentile(P, 99.8, 0)) / 2; return P - c
for i, (name, P, R, kind) in enumerate(cells):
    x0, y0 = PAD + (i % 2) * (W // 2), PAD + (i // 2) * (C + H + GAP); d.text((x0, y0), name, font=font, fill=(243, 243, 241)); y0 += H
    for box in (0, 1): d.rectangle([x0 + box * (C + PAD), y0, x0 + box * (C + PAD) + C, y0 + C], outline=(58, 58, 56), width=S)
    X = square(P @ VIEW.T); r = np.percentile(np.abs(X[:, :2]).max(1), 99.7) * 1.06; t = np.linspace(0, 1, len(X)); w = g.permutation(len(X))[:60000]; w = w[np.argsort(X[w, 2])]; ink = col(t[w]) * (.55 + .45 * np.clip(X[w, 2] / r * .5 + .5, 0, 1))[:, None]
    px = np.asarray(im).copy(); u_, v_ = (x0 + C / 2 + X[w, 0] / r * C / 2).astype(int), (y0 + C / 2 - X[w, 1] / r * C / 2).astype(int); ok = (u_ > x0 + 2) & (u_ < x0 + C - 3) & (v_ > y0 + 2) & (v_ < y0 + C - 3); n = 1 if len(w) > 20000 else 2
    for dx in range(n + 1):
        for dy in range(n + 1): px[v_[ok] + dy, u_[ok] + dx] = ink[ok]
    im = Image.fromarray(px); d = ImageDraw.Draw(im); x1 = x0 + C + PAD
    F = R.reshape(-1, 3); c = F.mean(0); _, _, ax = np.linalg.svd(F - c, full_matrices=False); Y = (R - c) @ ax[:2].T; Y -= (Y.reshape(-1, 2).max(0) + Y.reshape(-1, 2).min(0)) / 2; r2 = np.abs(Y).max() * 1.12; T = lambda y: (float(x1 + C / 2 + y[0] / r2 * C / 2), float(y0 + C / 2 - y[1] / r2 * C / 2)); n = len(Y)
    for j in range(n - (kind == "path")):
        c_ = tuple(int(v) for v in col(j / n)); pts = [T(y) for y in Y[j]] + [T(Y[j][0])] if kind == "faces" else [T(Y[j]), T(Y[j + 1])]; d.line(pts, fill=tuple(int(v * .8) for v in c_), width=int(1.4 * S))
    if kind == "path":
        for j in range(n): x, y = T(Y[j]); s = 2.2 * S; d.ellipse([x - s, y - s, x + s, y + s], fill=tuple(int(v) for v in col(j / n)))
    print(f"{name}: whole, {len(P)} points, box is {2 * r:.0f} levels across; run of {n}, box is {2 * r2:.0f} levels across, flattened direction holds {np.linalg.svd(F - c, compute_uv=False)[2] / np.linalg.svd(F - c, compute_uv=False)[1]:.2f} of the second")
im = im.resize((W // S, im.height // S), Image.LANCZOS); im.save("analysis/shapes-pages/compare.png", optimize=True); print(im.size)

def few(P, n): P = np.unique(P.round(1), axis=0); return P[np.sort(g.permutation(len(P))[:n])]
def flat(P, hue): z = P - P.mean(0); s = z @ np.array([-.45, .65, .6]) / np.abs(z).max(); return np.clip(np.array(hue)[None] * (.75 + .45 * s[:, None]), 0, 255)
allL = np.concatenate([lit(held(x, 6, 1))[::8] for x in L]); parts = []; H9 = [(231, 102, 36), (224, 177, 60), (51, 140, 237), (47, 191, 138), (167, 139, 250), (240, 106, 138), (120, 200, 230), (200, 220, 90), (230, 150, 210)]
for i, (n, P) in enumerate((("BREADTH", br), ("STEM", st), ("LOCUS", allL), ("ROOT", lit(ro)), ("DUAL", du), ("CULLET", cu), ("SLIM, averaged", sl), ("MOTH", mo), ("GOLDEN, top left", lit(go.reshape(-1, 3))))): P = few(P, 14000); parts.append(points(n, P.clip(0, 255), tints=flat(P, H9[i]), size=1.5, hidden=n not in ("STEM", "CULLET"))); print("model", n, len(P))
save("analysis/shapes-pages/same-scale.model.json", "Nine shapes at one scale", parts)
