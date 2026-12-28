"""The figures of the GOLDEN page.   nice PY -B analysis/golden-page/figures.py      (from the project folder; PY needs numpy, scipy, Pillow)
Colours are those of the video, not changed, except in fig-text.png (2.5 times brighter, and labelled so). Pixels are enlarged without smoothing."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.spatial import cKDTree
O = "analysis/golden-page/"; BG = (12, 12, 12); INK = (235, 235, 235); F = ImageFont.load_default(42)
V = np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8).reshape(769, 769, 3); P = np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB"))
d = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)]); D = d[np.minimum(np.arange(769 * 769) * 2 + 1, len(d) - 1)].reshape(769, 769, 3)
big = lambda a, z, w=None: Image.fromarray(np.kron(a, np.ones((z, w or z, 1), np.uint8)))
def pair(n, L, z, line=False):
    "two pictures side by side with a label over each"
    im = [big(a, z) for a, _ in L]; W = sum(i.width for i in im) + 24 * (len(im) - 1); C = Image.new("RGB", (W, im[0].height + 56), BG); g = ImageDraw.Draw(C); x = 0
    for i, (_, t) in zip(im, L): g.text((x, 2), t, INK, F); C.paste(i, (x, 56)); x += i.width + 24
    C.save(O + n, optimize=True); print(n, C.size); return C
# 1 the pattern
C = Image.new("RGB", (1000, 560), BG); g = ImageDraw.Draw(C); z = 60; A, B = (74, 104, 140), (238, 146, 48)
for k in range(8): g.text((62 + k * z + 30, 28), str(k), INK, F, anchor="mm"); g.text((34, 62 + k * z + 30), str(k), INK, F, anchor="mm")
for y in range(8):
    for x in range(8): g.rectangle((62 + x * z, 62 + y * z, 62 + x * z + z - 4, 62 + y * z + z - 4), B if y % 2 and x % 2 else A)
for y, c, t in ((150, A, ("First picture:", "three pixels in four")), (330, B, ("Second picture:", "one pixel in four,", "odd row and odd column"))):
    g.rectangle((580, y, 636, y + 56), c)
    for i, s in enumerate(t): g.text((656, y + 6 + 42 * i) if i == 0 else (580, y + 24 + 42 * i), s, INK, F if len(s) < 16 else ImageFont.load_default(36))
C.save(O + "fig-weave.png"); print("fig-weave.png", C.size)
# 2 the panels, separated: 192 columns each
for n, t, l, h in (("top-left", 0, 0, 376), ("top-right", 0, 386, 376), ("bottom-left", 386, 0, 288), ("bottom-right", 386, 386, 288)):
    a = V[t:t + h, l:l + 384]; pair(f"fig-{n}.png", ((a[::2, ::2], "First picture"), (a[1::2, 1::2], "Second picture")), 3)
# 3 single dots at the step; the place is the one with most dots of both colours
R = (V.max(2) > 60); best = max(range(386, 720), key=lambda c: min(R[540:560, c:c + 40].sum(), 150) + 3 * R[561:580:2, c + (c % 2 == 0):c + 40:2].sum() + 6 * (V[541:560:2, c + (c % 2 == 0):c + 40:2, 1] > 200).sum()); c0 = best // 2 * 2; r0, z = 536, 14
C = Image.new("RGB", (2 * 40 * z + 24, 48 * z + 56), BG); g = ImageDraw.Draw(C)
for k, t in enumerate(("All pixels", "The second picture only")):
    x0 = k * (40 * z + 24); g.text((x0, 6), t, INK, F)
    for y in range(48):
        for x in range(40):
            s = (r0 + y) % 2 and (c0 + x) % 2; q = (x0 + x * z, 56 + y * z, x0 + x * z + z - 2, 56 + y * z + z - 2)
            if k == 0 or s: g.rectangle(q, tuple(V[r0 + y, c0 + x].tolist()), outline=(70, 70, 70) if s else (28, 28, 28))
    g.line((x0, 56 + 24 * z - 1, x0 + 40 * z, 56 + 24 * z - 1), (235, 235, 235), 2)
C.save(O + "fig-step.png"); print("fig-step.png", C.size, "rows", r0, "to", r0 + 47, "columns", c0, "to", c0 + 39)
w = V[r0:r0 + 48, c0:c0 + 40].astype(int); Y, X = np.mgrid[r0:r0 + 48, c0:c0 + 40]; s = (Y % 2 == 1) & (X % 2 == 1); red = (abs(w - (128, 0, 0)).max(2) <= 16); gr = w[..., 1] > 200
for t, m in (("above", Y < 560), ("from row 560", Y >= 560)): print("  ", t, "dark red first", (red & m & ~s).sum(), "second", (red & m & s).sum(), "| bright green in it, first", (gr & m & ~s).sum(), "second", (gr & m & s).sum(), "| of", (m & ~s).sum(), "and", (m & s).sum())
# 4 the rectangle
pair("fig-rectangle.png", ((V[0:104:2, 643:769:2], "GOLDEN"), (D[19:123:2, 489:615:2], "DUAL")), 9)
# 5 the strip: each dot's colour guessed from the five dots of other rows (blocks of 8) whose DUAL colour is nearest, as in analysis/woven-sources/lead_check.py
K = np.array([(128, 0, 0), (128, 0, 128), (128, 128, 128), (128, 128, 0)]); y, x = np.mgrid[676:762, 0:769]; v = P[676:762].astype(int); lab = np.full(y.shape, -1)
for i, c in enumerate(K): lab[abs(v - c).max(2) <= 1] = i
f = (y % 2 == 0) | (x % 2 == 0); lab[~f] = -1; h = (y // 8) % 2; Q = D[676:762].astype(float); out = np.zeros(y.shape, int)
for t in (0, 1): m = (lab >= 0) & (h != t); n = cKDTree(Q[m]).query(Q[h == t], 5)[1]; out[h == t] = [np.bincount(r, minlength=4).argmax() for r in lab[m][n]]
print("strip: right for", round(float((out == lab)[lab >= 0].mean()), 3)); fill = np.zeros(y.shape, int)
for r in range(86): k = np.flatnonzero(lab[r] >= 0); fill[r] = lab[r][k[abs(np.arange(769)[:, None] - k).argmin(1)]] if len(k) else 0
c = slice(390, 765); C = Image.new("RGB", (1125, 4 * (86 * 3 + 56)), BG); g = ImageDraw.Draw(C)
for i, (a, t) in enumerate(((V[676:762, c], "GOLDEN's strip, right half"), (K[fill][:, c].astype(np.uint8), "Gaps filled with the nearest dot's color"), (D[676:762, c], "DUAL, same rows and columns"), (K[out][:, c].astype(np.uint8), "Colors predicted from DUAL"))): g.text((0, i * 314 + 6), t, INK, F); C.paste(big(a, 3), (0, i * 314 + 56))
C.save(O + "fig-strip.png", optimize=True); print("fig-strip.png", C.size)
# 6 the text, one repeat (51 columns) and a little more
C = Image.new("RGB", (1008, 2 * 176 + 2 * 56), BG); g = ImageDraw.Draw(C)
for i, (a, t) in enumerate(((V, "The video"), (P, "The 2022 version"))): g.text((0, i * 232 + 6), t + ", 2.5 times brighter", INK, F); C.paste(big((a[360:371, 437:500] * 2.5).clip(0, 255).astype(np.uint8), 16), (0, i * 232 + 56))
C.save(O + "fig-text.png"); print("fig-text.png", C.size)
