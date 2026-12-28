"""order.png, fend-order.png: two drawings of the page FEND, with the corrected list. lid.png: the lid with which Remesh closes the surface.
   nice PYTHON -B analysis/fend-page/v2/figures.py WORK OLDWORK     (project folder; WORK: dual-faces/decode.py's files, OLDWORK: dual-faces/sheet.py's)
After walk/figures.py, text-pages/figures.py and mnat-round19/fend19b.py (which squares lie off the sheet: more than 8 levels in space)."""
import sys, numpy as np; sys.path[:0] = ["analysis/dual-faces", "analysis/shorter-pages"]; from decode import rgb; import kit; from kit import *; kit.O = "analysis/fend-page/v2/"
from matplotlib import colormaps; from scipy.spatial import cKDTree
W, O = sys.argv[1:3]; L = np.concatenate([rgb(np.load(f"{W}/fend-{v}-webm.npy"))[2:50002] for v in range(20)]); m = L[3 * 29403:][:303930 * 3].reshape(-1, 3, 3).mean(1); z = np.load(O + "/sheet-8-SMOOTH.npz"); STOP = 289739; x = z["V"][z["F"]].mean(1)[:STOP].astype(float)
# order.png
im, d = sheet(990)
for k, (p, t, s) in enumerate(((x, "Calculated in Blender", "first 289,739 squares"), (m, "Sent in FEND", "303,930 squares"))):
    q = (p[:, :2] / 255 * 234).round().astype(int).clip(0, 234); a = np.full((235, 235, 3), 12.); a[q[::-1, 1], q[::-1, 0]] = colormaps["viridis"](.12 + .88 * np.arange(len(p))[::-1] / len(p))[:, :3] * 255     # where several squares fall on one pixel, the first one shows
    x0 = 20 + 490 * k; words(d, x0, 50, t, INK, 38); words(d, x0, 98, s, DIM, 34); put(im, a, x0, 120, 470, 470); d.rectangle([x0, 120, x0 + 470, 590], outline="#55555c", width=2)
g = (colormaps["viridis"](np.linspace(.12, 1, 300))[None, :, :3] * 255).repeat(2, 0); words(d, 20, 645, "Place in the list:  first", INK, 34); put(im, g, 400, 618, 300, 32); words(d, 720, 645, "last", INK, 34); words(d, 20, 715, "Squares in the five full boxes", INK, 36)
box = lambda p: np.bincount((p > np.array([127.69, 127.44, 98.19])) @ [4, 2, 1], minlength=8); A, B = box(z["V"][z["F"]].mean(1)), box(m); print("boxes, calculated", A.tolist(), "FEND", B.tolist(), "| calculated up to the stop", box(x).tolist())
for i, n in enumerate(("left, top, dark", "left, top, light", "left, bottom, dark", "left, bottom, light", "right, top, dark")):
    y = 770 + 48 * i; words(d, 20, y, f"{i + 1}  {n}", INK, 34)
    for j, v in enumerate((A[i], B[i])): d.rectangle([390, y - 32 + 18 * j, 390 + v / 430, y - 18 + 18 * j], fill=(BLUE, ORANGE)[j]); d.text(((820, 985)[j], y), f"{v:,}", font=font(34), fill=(BLUE, ORANGE)[j], anchor="rs")
d.text((835, 715), "Calculated", font=font(32), fill=BLUE, anchor="rs"); d.text((985, 715), "FEND", font=font(32), fill=ORANGE, anchor="rs"); save(im, "order.png")
# fend-order.png
im, d = sheet(1110)
for k, (f, t) in enumerate(((.07, "After 7%"), (.41, "After 41%"), (.85, "After 85%"), (1, "All 303,930"))):
    q = m[:int(len(m) * f)]; u, v = q[:, 0].round().astype(int).clip(0, 255), q[:, 1].round().astype(int).clip(0, 255); n, s = np.zeros((256, 256)), np.zeros((256, 256)); np.add.at(n, (v, u), 1); np.add.at(s, (v, u), q[:, 2]); a = np.where(n > 0, 12 + s / np.maximum(n, 1) * 1.25, 12.).clip(0, 255)[:, :, None].repeat(3, 2)
    x0, y0 = 20 + 490 * (k % 2), 70 + 540 * (k // 2); words(d, x0, y0 - 18, t, INK, 38); put(im, a, x0, y0, 470, 470); c = 470 * 127.6 / 256; d.rectangle([x0, y0, x0 + 470, y0 + 470], outline="#55555c", width=2); d.line([x0 + c, y0, x0 + c, y0 + 470], fill=ORANGE, width=2); d.line([x0, y0 + c, x0 + 470, y0 + c], fill=ORANGE, width=2)
save(im, "fend-order.png")
# lid.png: which squares lie off the sheet
C = np.load(O + "/chart3.npy").astype(float)[..., 2]
def at(p): u, v = (p[:, 0] / 255 * 99).clip(0, 98.999), (p[:, 1] / 255 * 99).clip(0, 98.999); c, r = u.astype(int), v.astype(int); a, b = u - c, v - r; return C[r, c] * (1 - a) * (1 - b) + C[r, c + 1] * a * (1 - b) + C[r + 1, c] * (1 - a) * b + C[r + 1, c + 1] * a * b
h = np.linspace(0, 255, 99 * 8 + 1); r, q = np.meshgrid(h, h); P = np.c_[r.ravel(), q.ravel(), np.zeros(r.size)]; P[:, 2] = at(P); Z = P[:, 2].reshape(r.shape); add = [P]
for ax in (0, 1):
    i = np.argwhere(np.abs(np.diff(Z, axis=ax)) > 1); b = i + ([1, 0] if ax == 0 else [0, 1]); pa, pb = (np.c_[r[k[:, 0], k[:, 1]], q[k[:, 0], k[:, 1]], Z[k[:, 0], k[:, 1]]] for k in (i, b)); add += [pa + (pb - pa) * t for t in np.arange(1, 8) / 8]
T = cKDTree(np.concatenate(add)); off = [p[T.query(p)[0] > 8] for p in (m, x)]; print("off the sheet: FEND", len(off[0]), "calculated up to the stop", len(off[1]))
back = 12 + (C[:99, :99].clip(20, 175) - 20) / 155 * 150; im, d = sheet(1010)
for k, (p, t) in enumerate(((off[0], "Sent in FEND"), (off[1], "Calculated in Blender"))):
    x0 = 20 + 490 * k; words(d, x0, 50, t, INK, 38); words(d, x0, 96, f"{len(p):,} squares off the sheet", DIM, 32); put(im, back[:, :, None].repeat(3, 2), x0, 116, 470, 470); [d.ellipse([x0 + a - 2, 116 + b - 2, x0 + a + 2, 116 + b + 2], fill=ORANGE) for a, b in p[:, :2] / 255 * 470]
G = 214; [d.line([20 + 490 * k, 116 + G / 255 * 470, 490 + 490 * k, 116 + G / 255 * 470], fill=BLUE, width=3) for k in (0, 1)]
words(d, 20, 640, "A cut along the blue line, seen from the side", INK, 38); X = lambda a: 20 + (a - 40) / 150 * 960; Y = lambda b: 690 + (b - 20) / 150 * 230      # low blue, nearest to the viewer, is above
w = np.linspace(40, 190, 1200); d.line([(X(a), Y(b)) for a, b in zip(w, at(np.c_[w, np.full(1200, G), 0 * w]))], fill="#9a9aa0", width=5)
near = off[0][np.abs(off[0][:, 1] - G) < 2]; print("FEND's squares off the sheet within 2 levels of green", G, ":", len(near), "red", near[:, 0].min().round(), "to", near[:, 0].max().round(), "blue", near[:, 2].min().round(), "to", near[:, 2].max().round()); [d.ellipse([X(a) - 6, Y(b) - 6, X(a) + 6, Y(b) + 6], fill=ORANGE) for a, _, b in near]
words(d, 20, 980, "Gray: chart 3. Orange: FEND's squares off it", INK, 34); save(im, "lid.png")
