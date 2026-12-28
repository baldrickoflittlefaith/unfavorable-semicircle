"""Pictures drawn by this program. Line pictures: dark, outlines mostly at 45 degrees, eight brightnesses, dots. Textures: bright everywhere. None is made to tile. None copies BROTHER."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as blur
N = 512; LEVELS = (61, 66, 121, 126, 170, 200, 216, 221)
grey = lambda g: np.repeat(np.asarray(g, float)[..., None], 3, 2)


def lines(seed):
    r = np.random.default_rng(seed); im = Image.new("L", (N, N)); d = ImageDraw.Draw(im); col = lambda: int(r.choice(LEVELS)); p = lambda: r.integers(-60, N + 60, 2)
    for _ in range(48):                                                    # single and double long slanted lines
        x, y = p(); k = int(r.integers(120, 500)); s = r.choice([-1, 1]); c = col()
        for m in range(int(r.integers(1, 3))): d.line([(x + 7 * m, y - 7 * s * m), (x + 7 * m + k, y - 7 * s * m + s * k)], fill=c, width=int(r.integers(1, 4)))
    for _ in range(14):
        x, y = p(); k = int(r.integers(15, 90)); d.ellipse([x - k, y - k, x + k, y + k], outline=col(), width=int(r.integers(1, 4)))
    for _ in range(14):
        x, y = p(); u, v = r.integers(10, 80, 2); d.polygon([(x, y), (x + u, y + u), (x + u - v, y + u + v), (x - v, y + v)], outline=col())
    g = np.array(im); q = r.random((N, N)); g[q < .03] = 0; e = q > .99; g[e] = r.choice(LEVELS, e.sum()); return grey(g)


def changed(I, seed, lost=.0, dots=.98):
    "a later state of a line picture: blotches of 2 to 3 pixels darken it unevenly, some places are lost, dots are laid over"
    r = np.random.default_rng(seed); z = blur(r.standard_normal((N, N)), 1); z /= z.std(); o = I[..., 0] * np.clip(.66 + .42 * z - lost, 0, 1.1); e = r.random((N, N)) > dots; o[e] = r.uniform(30, 230, e.sum()); return grey(np.clip(o, 0, 255))


def texture(kind, seed):
    r = np.random.default_rng(seed); z = lambda s: (lambda b: (b - b.mean()) / b.std())(blur(r.standard_normal((N, N)), s, mode="nearest"))
    if kind == "clouds": g = 128 + 25 * z(40) + 20 * z(12) + 12 * z(3) + 6 * z(.7)
    if kind == "grain": g = 120 + 30 * z((2, 30)) + 20 * z((1, 12)) + 10 * z(40)
    y, x = np.mgrid[:N, :N]
    if kind == "cells":
        q = r.uniform(-20, N + 20, (260, 2)); a = np.full((N, N), 1e9); b = a.copy()
        for u, v in q: d = np.hypot(y - u, x - v); b = np.minimum(b, np.maximum(a, d)); a = np.minimum(a, d)
        g = 60 + np.clip((b - a) * 14, 0, 110) + 12 * z(1)
    if kind == "bricks": row = y // 37; g = np.where((y % 37 < 4) | ((x + row * 31) % 83 < 4), 190, 105) + 15 * z(5) + 12 * z(.8) + 10 * z(60)
    return grey(np.clip(g, 0, 255))
