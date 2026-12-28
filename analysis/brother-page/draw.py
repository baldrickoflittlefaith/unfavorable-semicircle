"""The four drawings of the square that stands twice in BROTHER, on a dark ground and with letters for a phone.

    python3 -B analysis/brother-page/draw.py        (from the project folder)

Reads BROTHER-picture.png beside it, which checks/true-sizes/picture_size.py writes from the 32 videos. The earlier drawings of the same
things are analysis/mnat-repo/pictures/brother-square.png, analysis/mnat-round13/corner-as-posted.png and corner-lacking.png, and
analysis/mnat-round12/brother-levels.png; the limits are those of their programs.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import maximum_filter, uniform_filter

OUT = "analysis/brother-page/"
GROUND, INK, ORANGE, BLUE = "#0c0c0c", "#f2f2f2", (255, 140, 0), np.array([90, 160, 255.])
font = lambda size: ImageFont.truetype("DejaVuSans.ttf", size)
P = np.asarray(Image.open(OUT + "BROTHER-picture.png").convert("RGB")).astype(int)
Y, X = np.mgrid[:512, :512]
FAR = abs(Y - 255.5) + abs(X - 255.5)                                    # from the middle of the picture, along the rows and columns
IN = FAR <= 146                                                          # well inside the square
MIDDLE, CORNER = P, np.roll(P, (256, 256), (0, 1))                       # the second brings the four corners together in the middle
CUT = slice(108, 404)


def large(a, k):
    return Image.fromarray(np.repeat(np.repeat(np.clip(a, 0, 255).astype(np.uint8), k, 0), k, 1))


def pair(tiles, names, size, file):
    w, h = tiles[0].size
    im = Image.new("RGB", (2 * w + 60, h + 2 * size + 20), GROUND)
    d = ImageDraw.Draw(im)
    for i, (t, n) in enumerate(zip(tiles, names)):
        x = 20 + i * (w + 20)
        im.paste(t, (x, 2 * size))
        d.text((x + w / 2, size), n, font=font(size), fill=INK, anchor="mm")
    im.save(OUT + file, optimize=True)


def outlined(a):
    im = large(a[CUT, CUT], 2)
    m, r = (255.5 - CUT.start + .5) * 2, 150 * 2                          # the copy ends 150 pixels from its middle
    ImageDraw.Draw(im).line([(m, m - r), (m + r, m), (m, m + r), (m - r, m), (m, m - r)], fill=ORANGE, width=3)
    return im


pair([outlined(MIDDLE), outlined(CORNER)], ["The middle", "The four corners"], 46, "square.png")
alone = lambda a: large(np.where(IN[..., None], a, 12)[CUT, CUT], 3)
pair([alone(CORNER), alone(MIDDLE)], ["The four corners", "The middle"], 66, "square-as-posted.png")

# Turned by 45 degrees, two steps to a pixel, nearest pixel only. Blue: lit here, dark in the other square and in the pixels around
g = np.arange(-104, 104, .5) + .25
V, U = np.meshgrid(g, g, indexing="ij")
s = .5 ** .5
rows, cols = np.round(255.5 + (V - U) * s).astype(int), np.round(255.5 + (V + U) * s).astype(int)


def lacking(a, b):
    a, b = a.max(2), maximum_filter(b.max(2), 3)
    out = np.repeat((a * .4)[..., None], 3, 2)
    out[(a >= 40) & (b <= 10)] = BLUE
    return large(out[rows, cols], 2)


pair([lacking(CORNER, MIDDLE), lacking(MIDDLE, CORNER)], ["Blue: corners only", "Blue: middle only"], 62, "square-lacking.png")

# The few exact brightnesses, and the share of the lit values on them in windows of 24 x 24 pixels
lit = CORNER[IN]
lit = lit[lit > 20]
levels = np.flatnonzero(np.bincount(lit, minlength=256) >= .015 * len(lit))
near = np.unique(levels[:, None] + np.arange(-2, 3))
print("levels:", levels.tolist())
is_lit = P > 20
hits, all_lit = [uniform_filter(q.sum(2).astype(float), 24, mode="wrap") for q in (is_lit & np.isin(P, near), is_lit)]
share = np.where(all_lit > .15, hits / np.maximum(all_lit, 1e-9), np.nan)
low, high = np.array([24, 60, 140.]), np.array([255, 224, 90.])
colour = np.where(np.isnan(share)[..., None], 70, low + (high - low) * np.nan_to_num(share)[..., None])
part = slice(195, 262), slice(256, 345)
im = Image.new("RGB", (1128, 1810), GROUND)
d = ImageDraw.Draw(im)
write = lambda x, y, words, size=42, anchor="mm": d.text((x, y), words, font=font(size), fill=INK, anchor=anchor)
write(564, 36, "One place in both squares")
for i, (a, n) in enumerate(((CORNER, "The corners"), (MIDDLE, "The middle"))):
    im.paste(large(a[part], 6), (20 + i * 554, 130))
    write(287 + i * 554, 98, n, 40)
write(564, 590, "Share of exact brightnesses")
im.paste(large(colour, 2), (52, 630))
for x in range(600):
    d.line([264 + x, 1690, 264 + x, 1730], fill=tuple((low + (high - low) * x / 599).astype(int)))
write(250, 1710, "none", 40, "rm")
write(878, 1710, "all", 40, "lm")
write(564, 1772, "Gray: too few lit pixels", 40)
im.save(OUT + "levels.png", optimize=True)
