#!/usr/bin/env python3
"""Draws held.png and rows.png.   nice python3 -B analysis/twitter-page/walk/figures.py   (project folder; numpy, Pillow, matplotlib for its fonts)"""
import re, sys
import numpy as np
sys.path.insert(0, "analysis/shorter-pages"); import kit
from kit import BG, INK, DIM, ORANGE, BLUE, sheet, words
O = "analysis/twitter-page/walk/"; GREY = "#5a5a58"
# 1. Held and lost, by series (recount.txt, part 1)
R = [("EL", 4891, 1394), ("RIA", 625, 214), ("LEE", 16384, 7653), ("CAB", 1009, 1009), ("MUL", 3979, 3979), ("April 10", 932, 932), ("NIL", 30014, 4282), ("DEPTH", 29747, 6621), ("POINT", 5804, 3250)]
words = lambda d, x, y, t, c=INK, n=36, a="ls": d.text((x, y), t, font=kit.font(n), fill=c, anchor=a)
im, d = sheet(100 + 72 * len(R)); d.rectangle([20, 26, 50, 56], fill=BLUE); words(d, 62, 54, "held"); d.rectangle([180, 26, 210, 56], fill=GREY); words(d, 222, 54, "lost"); words(d, 980, 54, "held of posted", DIM, a="rs")
for i, (s, n, h) in enumerate(R):
    y = 92 + 72 * i; w = lambda k: 190 + max(3, round(k / 30014 * 490)); words(d, 20, y + 42, s)
    d.rectangle([190, y + 6, w(n), y + 50], fill=GREY); d.rectangle([190, y + 6, w(h), y + 50], fill=BLUE); words(d, 980, y + 42, f"{h:,} of {n:,}", n=34, a="rs")
im.save(O + "held.png", optimize=True)
# 2. Likeness at every row length, EL and MUL: the measure of analysis/twitter-pages/draw.py
def rgb(c):
    y, u, v = (c[:, k].astype(float) for k in range(3)); y = (y - 16) * 255 / 219; u = (u - 128) * 255 / 224; v = (v - 128) * 255 / 224
    return np.clip(np.stack([y + 1.402 * v, y - .344 * u - .714 * v, y + 1.772 * u], 1), 0, 255)
def like(a, w):
    x, y = a[w:], a[:-w]; ok = ~np.isnan(x[:, 0]) & ~np.isnan(y[:, 0]); x, y = x[ok], y[ok]
    return np.mean([np.corrcoef(x[:, k], y[:, k])[0, 1] for k in range(3) if x[:, k].std() > .5 and y[:, k].std() > .5])
im, d = sheet(900)
for j, (s, total, best) in enumerate((("EL", 4891, 70), ("MUL", 4096, 64))):
    z = np.load(f"analysis/blends/data/clips-{s}.npz"); n = np.array([int(re.match(rf"♐{s} (\d+)", t)[1]) for t in z["stem"]]); c = np.full((total, 3), np.nan); c[n] = rgb(z["whole"])
    W = np.arange(20, 161); v = [like(c, int(k)) for k in W]; print(s, [(int(k), round(float(v[k - 20]), 3)) for k in (best - 1, best, best + 1, 2 * best)])
    top = 70 + 410 * j; X = lambda k: 110 + (k - 20) * 6.1; Y = lambda q: top + 290 - q * 600
    words(d, 20, top - 20, f"{s}: {best} clips to a row")
    for q in (0, .2, .4): d.line([110, Y(q), 966, Y(q)], fill="#333", width=2); words(d, 96, Y(q) + 12, f"{q:g}", DIM, 34, "rs")
    d.line([(X(k), Y(q)) for k, q in zip(W, v)], fill=BLUE, width=5, joint="curve")
    for k in (best, 2 * best): kit.ring(d, X(k), Y(v[k - 20]), 13, ORANGE); words(d, X(k) + 24, Y(v[k - 20]) + 2, str(k), ORANGE, 34)
    if j:
        for k in (20, 60, 100, 140): words(d, X(k), top + 360, str(k), DIM, 34, "ms")
words(d, 540, 890, "Row length tried, in clips", DIM, 34, "ms"); im.save(O + "rows.png", optimize=True)
