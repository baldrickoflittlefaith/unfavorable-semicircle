"""Pictures. Measures nothing.   PY -B analysis/brother-level/figures.py"""
from common import *
from PIL import ImageDraw, ImageFont
from cuts import run, sides, share, ST, W as WW
P = A.astype(np.uint8)
try: font = ImageFont.truetype("DejaVuSans.ttf", 22)
except OSError: font = ImageFont.load_default(22)
def turn(p, k, inside=None, back=(38, 38, 48)):
    """The octagon, level, k = size of a pixel, nearest pixel. Up in the result = the direction of the upper right corner (column - row high is right when turned the usual way)."""
    n = int(round(512 * k)) + 40; y, x = (np.mgrid[:n, :n] - (n - 1) / 2) / k; s = np.sqrt(.5)
    c, r = 255.5 + (x + y) * s, 255.5 + (y - x) * s                                     # x = along column - row, y = along column + row
    i, j = np.round(r).astype(int), np.round(c).astype(int); ok = (i >= 0) & (i < 512) & (j >= 0) & (j < 512)
    u, v = j - i, i + j - 511; ok &= (u >= -360) & (u <= 361) & (v >= -362) & (v <= 361); o = np.empty((n, n, 3), np.uint8); o[:] = back; o[ok] = p[i[ok], j[ok]]; return o
o = turn(P, 4); Image.fromarray(o).save(OUT + "level-proven.png", optimize=True)
for q in (1, 2, 3): Image.fromarray(np.rot90(o, q)).save(OUT + f"level-proven-turned-{90 * q}.png", optimize=True)
# the operation: posted picture with the parts marked
K = 3; big = Image.fromarray(P.repeat(K, 0).repeat(K, 1)); d = ImageDraw.Draw(big, "RGBA"); a = 150 * K; e = 512 * K - 1
for t in ([(0, 0), (a, 0), (0, a)], [(e, 0), (e - a, 0), (e, a)], [(0, e), (0, e - a), (a, e)], [(e, e), (e - a, e), (e, e - a)]): d.polygon(t, fill=(255, 140, 0, 60), outline=(255, 140, 0, 255), width=3)
m = e / 2; d.polygon([(m, m - a), (m + a, m), (m, m + a), (m - a, m)], outline=(80, 170, 255, 255), width=3); big.save(OUT + "map-parts.png", optimize=True)
# map of the finds on the level frame, picture beside itself
dd, f, _ = run(g); N = 1448; k = 2 * np.sqrt(.5)   # pixels per step
yy, xx = np.mgrid[:N, :N]; s = np.sqrt(.5); X, Y = xx / 2 - 100, yy / 2 - 300; c, r = np.round((X + Y) * s).astype(int), np.round((Y - X) * s).astype(int)
im = Image.fromarray((P[r % 512, c % 512] * .55).astype(np.uint8)); d = ImageDraw.Draw(im); px = lambda u: (u * s + 100) * 2; py = lambda v: (v * s + 300) * 2; S = sides(0, 0, 150)
for kk in "uv":
    for l, w, n, mm in f[kk]:
        o = 511 if kk == "v" else 0; q0, q1 = w * ST - o, w * ST + (n - 1) * ST + WW - o; known = any(z[0] == kk and share({kk: [(l, w, n, mm)]}, z) > .1 for z in S)
        for i in range(-3, 4):
            for j in range(-3, 4):
                if (i + j) % 2: continue
                p1, a0, a1 = l + o + .5 + 512 * i, q0 + 512 * j, q1 + 512 * j; col = (255, 140, 0) if known else (90, 150, 255)
                d.line([(px(p1), py(a0)), (px(p1), py(a1))] if kk == "u" else [(px(a0), py(p1)), (px(a1), py(p1))], fill=col, width=4 if known else 2)
for i in range(-3, 4):
    for j in range(-3, 4):
        if (i + j) % 2 == 0: d.rectangle([px(-150 + 512 * i), py(-151 + 512 * j), px(151 + 512 * i), py(149 + 512 * j)], outline=(255, 60, 60), width=2)
im.save(OUT + "map-cuts.png", optimize=True)
