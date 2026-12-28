"""The second picture and its controls.   nice PYTHON -B analysis/breadth-hidden/figure.py WORK   (after nature.py)   Writes analysis/breadth-hidden/breadth-hidden.png"""
import sys, numpy as np, matplotlib; from PIL import Image, ImageDraw, ImageFont; from scipy.ndimage import gaussian_filter as gf
W = sys.argv[1]; H = np.load(W + "/source.npz")["H"]; rng = np.random.default_rng(0); BG = (12, 12, 12); C = np.array([[225, 60, 55], [225, 205, 60], [60, 185, 80], [70, 200, 215], [75, 105, 235], [205, 80, 205], [150, 150, 150], BG], np.uint8)
F = ImageFont.truetype(matplotlib.get_data_path() + "/fonts/ttf/DejaVuSans.ttf", 19)
def share(v, ok, s=(1.2, 3)): return gf((v & ok).astype(float), s) / np.maximum(gf(ok.astype(float), s), 1e-3)
grey = lambda a, top: np.repeat((12 + 228 * np.clip(a / top, 0, 1)).astype(np.uint8)[..., None], 3, 2)
red = lambda H: grey(share(np.isin(H, (0, 1, 5)), (H >= 0) & (H < 6)), .6); un = lambda H: grey(share(H == 6, H >= 0), .4); X = rng.permutation(H.ravel()).reshape(H.shape)
P = [("The second picture, 1,024 x 128 pixels: hue read for each pixel (black: not readable; gray: color left unchanged)", C[H], (1536, 384)), ("Detail: columns 0 to 255, rows 24 to 63", C[H[24:64, :256]], (1536, 240)), ("Share of pixels with red, smoothed. Black: none", red(H), (1536, 384)), ("Share of unchanged pixels, smoothed. Black: none", un(H), (1536, 384)), ("Control made by this project: share with red, same pixels in random order", red(X), (1536, 384))]
hh = sum(p[2][1] + 44 for p in P) + 12; im = Image.new("RGB", (1576, hh), BG); d = ImageDraw.Draw(im); y = 8
for t, a, s in P: d.text((20, y + 6), t, font=F, fill=(205, 205, 205)); im.paste(Image.fromarray(a).resize(s, 0), (20, y + 34)); y += s[1] + 44
im.save("analysis/breadth-hidden/breadth-hidden.png", optimize=True); print(im.size)
