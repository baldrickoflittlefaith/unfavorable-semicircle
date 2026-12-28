"""Shared parts of the drawings in this folder: 1,000 pixels wide, dark, with letters that can be read on a phone."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager
BG, INK, DIM, ORANGE, BLUE, GREEN = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#ff8a3d", "#5aa9ff", "#4fd39b"; O = "analysis/shorter-pages/"
font = lambda n: ImageFont.truetype(font_manager.findfont("Noto Sans"), n)
def sheet(h, w=1000): im = Image.new("RGB", (w, h), BG); return im, ImageDraw.Draw(im)
def put(im, a, x, y, w, h, smooth=False): im.paste(Image.fromarray(np.asarray(a).clip(0, 255).astype(np.uint8)).convert("RGB").resize((w, h), Image.BICUBIC if smooth else Image.NEAREST), (x, y))
def ring(d, x, y, r, c, w=5): d.ellipse([x - r, y - r, x + r, y + r], outline=c, width=w)
def words(d, x, y, t, c=INK, n=36, a="ls"): d.text((x, y), t, font=font(n), fill=c, anchor=a, stroke_width=8 if a != "ls" else 0, stroke_fill="#000000")
def arrow(d, x0, y0, x1, y1, c=ORANGE, w=6):
    d.line([x0, y0, x1, y1], fill=c, width=w); a = np.arctan2(y1 - y0, x1 - x0)
    d.polygon([(x1 + 4 * np.cos(a), y1 + 4 * np.sin(a))] + [(x1 - 26 * np.cos(a + s), y1 - 26 * np.sin(a + s)) for s in (.45, -.45)], fill=c)
def mean(a, s):   # a round (Gaussian) average, s pixels wide
    from scipy.ndimage import gaussian_filter; return gaussian_filter(a.astype(float), (s, s) + (0,) * (a.ndim - 2), mode="nearest")
def save(im, n): im.save(O + n, optimize=True); print(n, im.size)
