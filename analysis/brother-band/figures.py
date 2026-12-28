"""Pictures: where the band stands twice, the bars at their full length in four directions, and the directions of the lines.   ... figures.py PICTURE LINES2.npz (written by lines2.py)"""
from common import *
from PIL import Image, ImageDraw
import runpy
Z = 6
def level(im, k0, k1, v0, v1, r0=0, c0=0, Z=6):          # turned by exactly 45 degrees, nearest pixel; across = row + column, up = column - row
    u = Z / 2 ** .5; X, Y = np.meshgrid(np.arange(int((k1 - k0) * u)), np.arange(int((v1 - v0) * u))); k = k0 + (X + .5) / u; v = v1 - (Y + .5) / u
    return im[(np.round((k - v) / 2).astype(int) + r0) % 512, (np.round((k + v) / 2).astype(int) + c0) % 512].astype(np.uint8)
def lab(im, t): i = Image.fromarray(im).convert("RGB"); o = Image.new("RGB", (i.size[0], i.size[1] + 18), (90,) * 3); o.paste(i, (0, 18)); ImageDraw.Draw(o).text((4, 3), t, fill=(255,) * 3); return o
def stack(P, col): 
    w, h = P[0].size; n = -(-len(P) // col); o = Image.new("RGB", (col * (w + 8) - 8, n * (h + 8) - 8), (90,) * 3)
    for i, p in enumerate(P): o.paste(p, (i % col * (w + 8), i // col * (h + 8)))
    return o
full = level(A, 340, 500, -412, -272, -256, 256); W = {"as turned": lambda x: x, "turned by 180 degrees": lambda x: x[::-1, ::-1], "mirrored left to right": lambda x: x[:, ::-1], "mirrored top to bottom": lambda x: x[::-1]}
stack([lab(h(full), "middle of BROTHER, bars at full length, raw pixels: " + n) for n, h in W.items()], 2).save(OUT + "bars-full-length.png")
z = 3; B = Image.fromarray(np.repeat(np.repeat(A.astype(np.uint8), z, 0), z, 1)); d = ImageDraw.Draw(B); P = lambda y, x: (x * z, y * z); O = (255, 140, 0); CY = (0, 220, 255)
sq = [(255 - 150, 255), (255, 405), (405, 255), (255, 105)]; d.line([P(*p) for p in sq + sq[:1]], fill=O, width=3)
for (a, b) in (((0, 150), (150, 0)), ((511, 150), (361, 0)), ((361, 511), (511, 361)), ((150, 511), (0, 361))): d.line([P(*a), P(*b)], fill=O, width=3)
def box(r0, c0):
    q = [((k - v) / 2 + r0, (k + v) / 2 + c0) for k, v in ((363, -361), (493, -361), (493, -405), (363, -405))]; d.line([P(*p) for p in q + q[:1]], fill=CY, width=3)
box(0, 0); box(0, 512); box(-256, 256); B.save(OUT + "where-it-repeats.png")
S = np.load(sys.argv[2]); L, M, qu = S["L"], S["M"], S["quiet"]; I = Image.fromarray(np.repeat(np.repeat((A * .35).astype(np.uint8), z, 0), z, 1)); d = ImageDraw.Draw(I)
for (_, _, ln, y, x, _), (t, _), k in zip(L, M, qu):
    if not k: continue
    f = min((0, 45, 90, 135), key=lambda q: abs((t - q + 90) % 180 - 90)); off = abs((t - f + 90) % 180 - 90) > 3; col = (255, 60, 60) if off else {0: (90, 160, 255), 90: (90, 160, 255), 45: (255, 210, 0), 135: (60, 230, 120)}[f]
    a = np.deg2rad(t); u, v = ln / 2 * np.cos(a), ln / 2 * np.sin(a); d.line([P(y + v, x - u), P(y - v, x + u)], fill=col, width=4)
o = Image.new("RGB", (I.size[0], I.size[1] + 24), (0, 0, 0)); o.paste(I, (0, 24)); d = ImageDraw.Draw(o); x = 6
for t, c in (("within 3 degrees of 45 (rising)", (255, 210, 0)), ("of 135 (falling)", (60, 230, 120)), ("of 0 (level)", (90, 160, 255)), ("other angles", (255, 60, 60))): d.text((x, 6), t, fill=c); x += 260
o.save(OUT + "directions.png")
