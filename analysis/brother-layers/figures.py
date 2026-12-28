"""The two figures. In the project folder: python3 -B analysis/brother-layers/figures.py"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path[:0] = ["analysis/brother-layers"]
from lean import picture
P = "analysis/brother-layers/"; BG = (12, 12, 12); T = lambda s: ImageFont.truetype("DejaVuSans.ttf", s)
I = np.clip(picture() * 1.6, 0, 255).astype(np.uint8); rd = lambda n: np.array(Image.open(P + n)); L = rd("lines-down-left.png"); W = rd("without-lines-down-left.png")
c = Image.new("RGB", (1056, 1180), BG); d = ImageDraw.Draw(c)
for k, (a, t) in enumerate(((I, "As sent"), (W, "Slanted lines taken out"), (np.clip(L * 3., 0, 255).astype(np.uint8), "Taken out (3 × brighter)"), (np.stack([np.roll(I[r], r, 0) for r in range(512)]), "Each row slid by one more"))):
    x, y = 8 + 528 * (k % 2), 8 + 590 * (k // 2); d.text((x, y), t, fill=(235, 235, 235), font=T(36)); c.paste(Image.fromarray(a), (x, y + 54))
c.save(P + "removed.png")
# the cut: the last 32 columns and, right of the orange mark, the first 32, rows 180 to 299, put together in the two ways foretold
r0, n, w, z = 180, 120, 32, 8; c = Image.new("RGB", (1056, 1080), BG); d = ImageDraw.Draw(c)
for k, (s, t, u) in enumerate(((1, "As a 511 layer", "left part one row lower"), (0, "As a tiled picture", "same rows"))):
    im = Image.fromarray(np.concatenate([np.roll(I, s, 0)[r0:r0 + n, -w:], I[r0:r0 + n, :w]], 1)).resize((2 * w * z, n * z), 0); x = 8 + 528 * k; c.paste(im, (x, 116))
    d.text((x, 6), t, fill=(235, 235, 235), font=T(36)); d.text((x, 52), u, fill=(255, 176, 0), font=T(30)); d.line([(x + w * z, 114), (x + w * z, 96)], fill=(255, 176, 0), width=5)
c.save(P + "cut.png")
