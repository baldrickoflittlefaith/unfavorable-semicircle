"""Draws fig-parts.png: GOLDEN with its parts named. From the project folder: python -B analysis/golden-page/v2/figure.py (numpy, Pillow, matplotlib for its typeface)"""
import sys, numpy as np; sys.path.insert(0, "analysis/shorter-pages")
from PIL import Image, ImageDraw
from kit import font, BG, INK, DIM, ORANGE, BLUE, GREEN
G = np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8).reshape(769, 769, 3); Z = 1.25; X0, Y0 = 20, 20
im = Image.new("RGB", (1000, 1130), BG); s = int(769 * Z); im.paste(Image.fromarray((G * .5).astype(np.uint8)).resize((s, s), Image.BOX), (X0, Y0)); d = ImageDraw.Draw(im)
def box(t, b, l, r, c, w=5): d.rectangle([X0 + l * Z, Y0 + t * Z, X0 + (r + 1) * Z, Y0 + (b + 1) * Z], outline=c, width=w)
def name(x, y, t, c=INK, n=40):
    f = font(n); q = d.textbbox((X0 + x * Z, Y0 + y * Z), t, font=f, anchor="mm"); d.rectangle([q[0] - 10, q[1] - 8, q[2] + 10, q[3] + 8], fill=BG); d.text((X0 + x * Z, Y0 + y * Z), t, font=f, fill=c, anchor="mm")
for b in ((0, 375, 0, 383), (0, 375, 385, 768), (385, 673, 0, 383), (385, 768, 385, 768)): box(*b, "#e8e8e8", 3)
box(676, 768, 0, 768, ORANGE); box(0, 102, 643, 767, BLUE); box(363, 367, 387, 768, GREEN, 4)
name(192, 190, "Top left"); name(560, 220, "Top right"); name(192, 530, "Bottom left"); name(577, 530, "Bottom right"); name(384, 722, "Strip", ORANGE); name(700, 128, "Rectangle", BLUE, 34); name(577, 340, "Text", GREEN, 34)
for i, (c, t) in enumerate(((ORANGE, "Strip: dots made from DUAL, rows 676 to 768"), (BLUE, "Rectangle: a piece of DUAL"), (GREEN, "Text: rows 363 to 367"))): d.rectangle([20, 1008 + 38 * i, 50, 1034 + 38 * i], fill=c); d.text((66, 1021 + 38 * i), t, font=font(34), fill=INK, anchor="lm")
im.save("analysis/golden-page/v2/fig-parts.png", optimize=True)
