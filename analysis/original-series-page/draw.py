"""Draws four pictures for the page on the original series. Run from the project folder:
OMP_NUM_THREADS=1 nice python3 -B analysis/original-series-page/draw.py
Any Python with numpy, Pillow and matplotlib (for the font) will do."""
import csv, sys
import numpy as np
from PIL import Image
sys.path.insert(0, "analysis/shorter-pages")
from kit import sheet, words, font, INK, DIM, ORANGE, BLUE
O = "analysis/original-series-page/"
rows = sorted((r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed"), key=lambda r: int(r["order"]))
X = {}
for r in rows: X.setdefault(r["season"], []).append([max(0, int(r[c])) for c in "rgb"])   # -1: nine videos of which only the sound is saved
X = {k: np.array(v, np.uint8) for k, v in X.items()}; X["7b"] = X["7"][270:]
def lay(x, w): h = -(-len(x) // w); a = np.zeros((h * w, 3), np.uint8) + 12; a[:len(x)] = x; return a.reshape(h, w, 3)
def mean(n):   # the saved average of 36 layouts: squares of 6 pixels inside a border of 12
    a = np.asarray(Image.open(f"analysis/straighten2/season-{n}-averaged.png").convert("RGB"))[12:-12, 12:-12]; return a[3::6, 3::6]
def paste(im, a, x, y, w, h): im.paste(Image.fromarray(a).resize((w, h), Image.NEAREST), (x, y))
def pairs(list_, out):
    P, G = 490, 20; H = [max(round(lay(X[n], w).shape[0] * P / w), round(mean(n).shape[0] * P / 100)) for n, w in list_]
    im, d = sheet(sum(H) + 104 * len(H) + 30 * (len(H) - 1)); y = 0
    for (n, w), h in zip(list_, H):
        a, b = lay(X[n], w), mean(n); words(d, 0, y + 42, f"Season {n}, as posted", n=36); words(d, P + G, y + 42, f"Season {n}, estimate", n=36); words(d, 0, y + 84, f"{a.shape[0]} rows of {w}", DIM, 34); words(d, P + G, y + 84, f"{b.shape[0]} rows of {b.shape[1]}", DIM, 34)
        paste(im, a, 0, y + 104, P, round(a.shape[0] * P / w)); paste(im, b, P + G, y + 104, P, round(b.shape[0] * P / b.shape[1])); y += 104 + h + 30
    im.save(O + out, optimize=True); print(out, im.size)
pairs([("17", 95)], "season-17-pair.png"); pairs([("7b", 78), ("5", 70)], "seasons-7b-5-pairs.png")

# how unlike two videos of season 17 are, by their distance
x = X["17"].astype(float); s = x[np.random.default_rng(7).permutation(len(x))]; L = range(12, 251); f = lambda a: np.array([np.abs(a[g:] - a[:-g]).sum(1).mean() / 3 for g in L])
A, B = f(x), f(s); im, d = sheet(620); x0, x1, y0, y1, top = 90, 985, 500, 110, 100; words(d, 0, 40, "Average difference in color, in levels of 255", DIM, 34)
px = lambda g: x0 + (g - 12) / 238 * (x1 - x0); py = lambda v: y0 - v / top * (y0 - y1)
for v in (0, 50, 100): d.line([x0, py(v), x1, py(v)], fill="#333333", width=2); words(d, x0 - 12, py(v), str(v), DIM, 34, "rm")
for a, c in ((B, DIM), (A, ORANGE)): d.line([(px(g), py(v)) for g, v in zip(L, a)], fill=c, width=5, joint="curve")
for g in (12, 95, 186, 250): words(d, px(g) if g < 250 else x1 - 25, y0 + 34, str(g), INK if g in (95, 186) else DIM, 34, "mm")
for g in (95, 186): d.line([px(g), py(A[g - 12]) + 8, px(g), y0], fill="#777777", width=2)
words(d, 540, 592, "Distance between two videos, in videos", DIM, 34, "mm"); words(d, 980, py(B.mean()) - 34, "Same videos, shuffled", DIM, 34, "rm"); words(d, 980, py(12), "Season 17, as posted", ORANGE, 34, "rm")
im.save(O + "row-distance.png", optimize=True); print("row-distance.png; lowest at", L[int(A.argmin())], A.min().round(1), "at 95", A[83].round(1), "at 186", A[174].round(1), "shuffled", B.mean().round(1), "scale top", max(A.max(), B.max()).round(1))

# where the dots lie
T = np.load("analysis/layout/tab.npz"); m = (T["season"] < 99) & T["ok"] & (T["depth"] > 4); h = np.bincount(T["dy"][m] * 50 + T["dx"][m], minlength=2500)
q = np.random.default_rng(1).multinomial(h.sum(), [1 / 2500] * 2500); top = max(h.max(), q.max()); im, d = sheet(554)
for i, (a, t) in enumerate(((h, "Dots of the videos"), (q, "Random places"))):
    words(d, i * 510, 44, t, n=36); paste(im, (a.reshape(50, 50, 1) * 255 / top).astype(np.uint8).repeat(3, 2), i * 510, 64, 490, 490)
im.save(O + "dots.png", optimize=True); print("dots.png", h.sum(), "dots, most at one place", h.max(), "and", q.max())
