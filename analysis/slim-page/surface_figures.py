"""Pictures for the page SLIM after its surface was found.  nice PYTHON -B analysis/slim-page/surface_figures.py   (project folder; imports analysis/slim-mesh/common.py)
corner-example.png   four neighbouring squares, the frames that send them, and the real colours of their corners in rounds 1 and 2
colours-surface.png  every corner in one added colour (its height on the surface): left at the place its colour gives in round 1, right at its place on the surface
surface-thumb.png    the surface, tinted in the order of the list (for the table of shapes)
four-clouds.png      analysis/3d-page/four-clouds.png with the line under SLIM 0 replaced"""
import sys; sys.path[:0] = ["analysis/shorter-pages", "analysis/slim-mesh"]
import matplotlib, kit; from kit import *; from common import joined
D = "analysis/slim-page/"; kit.O = D; X = joined(); R = 14130; cm = matplotlib.colormaps["plasma"]
Q = np.loadtxt("analysis/slim-mesh/squares.csv", delimiter=",", skiprows=1, dtype=int)[:, 1:]; C = np.loadtxt("analysis/slim-mesh/corners.csv", delimiter=",", skiprows=1, dtype=float)[:, 1:]; W = np.loadtxt("analysis/slim-mesh/corners-smoothed.csv", delimiter=",", skiprows=1)[:, 1:]
sent = Q[:, [0, 1, 3]].ravel()
def colour(r): return np.array([np.median(X[2 + r * R + np.where(sent == c)[0]], 0) if (sent == c).any() else [np.nan] * 3 for c in range(len(C))])
K = [colour(0), colour(1)]; print("corners never sent:", np.isnan(K[0][:, 0]).sum())
# 1. four squares round corner 506
S = (441, 456, 457, 461); mid = 506; im, d = sheet(760); cs = sorted({int(x) for s in S for x in Q[s]}); ax = [k for k in range(3) if np.ptp(C[cs][:, k]) > 0]; P = {c: C[c][ax] - C[mid][ax] for c in cs}
for j in (0, 1):
    x0, y0, L = 250 + j * 500, 330, 190; at = lambda c: (x0 + P[c][0] * L, y0 - P[c][1] * L); words(d, 30 + j * 500, 50, ("Round 1", "Round 2")[j], n=40)
    for s in S:
        a, b, h, e = Q[s]; d.line([at(b), at(h), at(e)], fill="#4a4a48", width=3); mx, my = np.mean([at(c) for c in (a, b, h, e)], 0); v = np.array([mx, my]); q = [tuple(np.array(at(c)) * .86 + v * .14) for c in (b, a, e)]; d.line(q, fill=ORANGE, width=7, joint="curve")
        f = 2 + 3 * s + j * R; words(d, int(mx), int(my) - 6, f"{f:,}", INK, 34, "ms"); words(d, int(mx), int(my) + 34, f"to {(f+2) if j == 0 else (f+2) % 1000:,}" if j == 0 else f"to {f+2:,}", INK, 34, "ms")
    for c in cs:
        x, y = at(c); r = 40 if c == mid else 28; d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(int(v) for v in K[j][c]), outline=INK if c == mid else "#8a8a88", width=6 if c == mid else 3); print("round", j + 1, "corner", c, "place", P[c], "colour", K[j][c], "frames", (2 + j * R + np.where(sent == c)[0]).tolist())
words(d, 30, 640, "Orange: the three corners sent, one frame each", ORANGE, 36); words(d, 30, 694, "White ring: one corner, sent by three squares", INK, 36); save(im, "corner-example.png")
# 2. colours against surface
def view(P, az, el): a, e = np.radians(az), np.radians(el); return P @ np.array([[np.cos(a), np.sin(a), 0], [-np.sin(a) * np.sin(e), np.cos(a) * np.sin(e), np.cos(e)], [np.sin(a) * np.cos(e), -np.cos(a) * np.cos(e), np.sin(e)]]).T
def solid(w, tint, az=30, el=20, span=34):
    k = 2; p = view(W - (W.max(0) + W.min(0)) / 2, az, el); t = Image.new("RGB", (w * k, w * k), BG); q = ImageDraw.Draw(t); f = p[Q]; nr = np.cross(f[:, 2] - f[:, 0], f[:, 3] - f[:, 1]); nr /= np.linalg.norm(nr, axis=1)[:, None] + 1e-9; nr *= np.sign(nr[:, 2:]); sh = .35 + .65 * np.clip(nr @ np.array([.35, .5, .79]), 0, 1); s = w * k / span
    for i in np.argsort(f[:, :, 2].mean(1)): q.polygon([(w * k / 2 + x * s, w * k / 2 - y * s) for x, y in f[i][:, :2]], fill=tuple(int(v * 255 * sh[i]) for v in tint[i][:3]))
    return t.resize((w, w), Image.LANCZOS)
z = (C[:, 2] - C[:, 2].min()) / np.ptp(C[:, 2]); im, d = sheet(640); words(d, 24, 46, "Colors of round 1", n=38); words(d, 520, 46, "The surface", n=38)
A = K[0]; ok = ~np.isnan(A[:, 0]); from importlib import import_module
cy, sy, cp, sp = np.cos(-.62), np.sin(-.62), np.cos(.42), np.sin(.42); M = np.array([[cy, 0, sy], [sp * sy, cp, -sp * cy], [-cp * sy, sp, cp * cy]]); p = (A - np.nanmedian(A, 0)) @ M.T; r = np.nanpercentile(np.abs(p[:, :2]), 99.7) * 1.05
for i in np.where(ok)[0][np.argsort(p[ok, 2])]:
    x, y = 250 + p[i, 0] / r * 225, 300 - p[i, 1] / r * 225; d.ellipse([x - 2.5, y - 2.5, x + 2.5, y + 2.5], fill=tuple(int(v * 255) for v in cm(.12 + .85 * z[i])[:3]))
im.paste(solid(480, cm(.12 + .85 * z[Q].mean(1))), (512, 70)); words(d, 24, 610, "Colors added: height on the surface, in both", DIM, 34); save(im, "colours-surface.png")
solid(300, cm(.12 + .85 * np.arange(len(Q)) / len(Q)), span=31).quantize(64, dither=0).save(D + "surface-thumb.png", optimize=True)
im = Image.open("analysis/3d-page/four-clouds.png").convert("RGB"); d = ImageDraw.Draw(im); d.rectangle([500, 642, 999, 694], fill=BG); words(d, 505, 680, "its surface does not show", DIM, 34); im.save(D + "four-clouds.png", optimize=True)
