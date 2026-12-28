"""series.png: what the 20 videos hold. remesh.png: how Remesh makes squares, and the order of the eight boxes. order.png: the calculated list beside the sent one.   PYTHON -B analysis/fend-page/walk/figures.py WORK OLDWORK   (decode.py's files; sheet.py's files; from the project folder)"""
import sys, numpy as np; sys.path[:0] = ["analysis/dual-faces", "analysis/shorter-pages"]; from points import fend; import kit; from kit import *; kit.O = "analysis/fend-page/walk/"
c = fend(sys.argv[1]); T = c[2:2 + 3 * 29403].reshape(3, 99, 99, 3, 3).mean(3)
im, d = sheet(1010); words(d, 20, 50, "One list of colors, cut into 20 videos")
GREY, PLUM = "#3a3a40", "#5c4a86"; SOUND = "".join("B" if v in (2, 4, 10, 11, 16, 17) else "C" if v in (5, 7, 9, 12, 14) else "A" for v in range(20)); tint = {"A": GREY, "B": "#2d6b4f", "C": "#8a4a1c"}
for v in range(20):                                              # ten videos in a row, at the scale of their frames
    x, y = 20 + 96 * (v % 10), 90 + 190 * (v // 10); d.rectangle([x, y, x + 90, y + 80], fill="#28527f"); a, b = [np.clip(f / 50000 - v, 0, 1) for f in (0, 88211)]
    for k in range(3):
        a, b = [np.clip((2 + 29403 * (k + e)) / 50000 - v, 0, 1) for e in (0, 1)]
        if b > a: d.rectangle([x + 90 * a, y, x + 90 * b, y + 80], fill=("#c9a13b", "#e0c06a", ORANGE)[k])
    d.text((x + 45, y + 41), str(v), font=font(34), fill="#ffffff" if v > 1 else "#0c0c0c", anchor="mm"); s = SOUND[v]; d.rectangle([x, y + 88, x + 90, y + 138], fill=tint[s]); d.text((x + 45, y + 113), s, font=font(34), fill=INK, anchor="mm")
for k, (col, t) in enumerate((("#c9a13b", "Charts 1 and 2"), (ORANGE, "Chart 3"), ("#28527f", "Second list"))): x = (20, 350, 560)[k]; d.rectangle([x, 488, x + 34, 522], fill=col); words(d, x + 46, 518, t, INK, 34)
words(d, 20, 572, "A, B, C: the three soundtracks", DIM, 34); words(d, 20, 650, "The three charts, each frame in its place")
for k in range(3): put(im, T[k], 20 + 325 * k, 680, 297, 297)
save(im, "series.png")
# A cut through chart 3, true to scale: a short stretch of one row of the net, red across and blue upwards. The stretch is the one whose blue rises or falls most evenly by 12 to 16 levels
c3 = np.load("analysis/dual-faces/chart3.npy"); side = 255 / .9; org = np.array([127.5 - side / 2, (c3[..., 2].min() + c3[..., 2].max()) / 2 - side / 2]); h = side / 256; M = 10; best = None
for r in range(5, 90):
    for q in range(3, 86):
        z = c3[r, q:q + M + 1, 2]
        if 12 <= np.ptp(z) <= 16:
            even = abs(z[-1] - z[0]) / np.abs(np.diff(z)).sum() - np.abs(np.diff(z, 2)).max() / 40
            if best is None or even > best[0]: best = (even, r, q)
_, r, q = best; red, blue = c3[r, q:q + M + 1, 0], c3[r, q:q + M + 1, 2]; print("cut: row", r + 1, "points", q + 1, "to", q + M + 1, "blue", blue.tolist())
u, w = (red - org[0]) / h, (blue - org[1]) / h; x0, lo = np.floor(u[0]) - 1, np.floor(w.min()) - 1; n = int(np.ceil(u[-1]) + 1 - x0); hi = np.ceil(w.max()) + 1; cell = 960 / n
im, d = sheet(1400); words(d, 20, 50, "A cut through the surface of chart 3"); X = lambda a: 20 + cell * (a - x0); Y = lambda b: 90 + cell * (hi - b)
for k in range(n + 1): d.line([X(x0 + k), Y(hi), X(x0 + k), Y(lo)], fill="#3a3a40", width=2)
for k in range(int(hi - lo) + 1): d.line([X(x0), Y(lo + k), X(x0 + n), Y(lo + k)], fill="#3a3a40", width=2)
hits = []
for a, b, a1, b1 in zip(u, w, u[1:], w[1:]):
    for k in range(int(np.ceil(a)), int(np.floor(a1)) + 1): hits.append((k, b + (b1 - b) * (k - a) / (a1 - a), 1))
    for k in range(int(np.ceil(min(b, b1))), int(np.floor(max(b, b1))) + 1): hits.append((a + (a1 - a) * (k - b) / (b1 - b), k, 0))
for a, b, up in hits:                                            # the crossed side of a small box is marked whole
    p = [(a, np.floor(b)), (a, np.floor(b) + 1)] if up else [(np.floor(a), b), (np.floor(a) + 1, b)]; d.line([(X(i), Y(j)) for i, j in p], fill=ORANGE, width=6)
d.line([(X(a), Y(b)) for a, b in zip(u, w)], fill=BLUE, width=6); [d.ellipse([X(a) - 9, Y(b) - 9, X(a) + 9, Y(b) + 9], fill=BLUE) for a, b in zip(u, w)]; print("crossed sides in the cut", len(hits)); y = Y(lo) + 56
for t, col in (("Blue: the surface; the dots are points of the net.", INK), ("Orange: each side of a small box that the surface", INK), ("crosses. Remesh makes one square at each of them.", INK)): words(d, 20, y, t, col, 36); y += 46
words(d, 20, y + 34, "The order of the eight large boxes", INK, 40); y += 70
for k, (x, t) in enumerate(((20, "left, top"), (260, "left, bottom"), (500, "right, top"), (740, "right, bottom"))):
    d.text((x + 115, y + 22), t, font=font(34), fill=DIM, anchor="mm")
    for j, (tt, col) in enumerate((("dark", "#4a4a50"), ("light", "#d8d8d4"))): i = 2 * k + j + 1; d.rectangle([x + 115 * j + 4, y + 50, x + 115 * j + 110, y + 130], fill=col); d.text((x + 115 * j + 57, y + 90), str(i), font=font(44), fill=INK if j == 0 else "#0c0c0c", anchor="mm")
save(im.crop((0, 0, 1000, int(y + 150))), "remesh.png")
# order.png: the calculated list and the sent one, coloured by the place in the list, and the squares in the five complete boxes
from matplotlib import colormaps
z = np.load(sys.argv[2] + "/sheet-8-SMOOTH.npz"); x = z["V"][z["F"]].mean(1)[:289722]; m = c[2 + 3 * 29403:]; m = m[:len(m) // 3 * 3].reshape(-1, 3, 3).mean(1)
im, d = sheet(990)
for k, (p, t, s) in enumerate(((x, "Calculated in Blender", "first 289,722 squares"), (m, "Sent in FEND", "303,929 squares"))):
    q = (p[:, :2] / 255 * 234).round().astype(int).clip(0, 234); a = np.full((235, 235, 3), 12.); a[q[::-1, 1], q[::-1, 0]] = colormaps["viridis"](.12 + .88 * np.arange(len(p))[::-1] / len(p))[:, :3] * 255     # where several squares fall on one pixel, the first one shows
    x0 = 20 + 490 * k; words(d, x0, 50, t, INK, 38); words(d, x0, 98, s, DIM, 34); put(im, a, x0, 120, 470, 470); d.rectangle([x0, 120, x0 + 470, 590], outline="#55555c", width=2)
g = (colormaps["viridis"](np.linspace(.12, 1, 300))[None, :, :3] * 255).repeat(2, 0); words(d, 20, 645, "Place in the list:  first", INK, 34); put(im, g, 400, 618, 300, 32); words(d, 720, 645, "last", INK, 34)
words(d, 20, 715, "Squares in the five full boxes", INK, 36)
for i, (n, a, b) in enumerate((("left, top", "dark", (21043, 20764)), ("left, top", "light", (98262, 102252)), ("left, bottom", "dark", (45721, 46247)), ("left, bottom", "light", (82506, 88491)), ("right, top", "dark", (41550, 41783)))):
    y = 770 + 48 * i; words(d, 20, y, f"{i + 1}  {n}, {a}", INK, 34)
    for j, v in enumerate(b): d.rectangle([390, y - 32 + 18 * j, 390 + v / 430, y - 18 + 18 * j], fill=(BLUE, ORANGE)[j]); d.text(((820, 985)[j], y), f"{v:,}", font=font(34), fill=(BLUE, ORANGE)[j], anchor="rs")
d.text((835, 715), "Calculated", font=font(32), fill=BLUE, anchor="rs"); d.text((985, 715), "FEND", font=font(32), fill=ORANGE, anchor="rs")
save(im, "order.png")
