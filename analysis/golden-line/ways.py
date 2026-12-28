"""Ways of placing letters, tried on HARVEST's proven sentence only. python -B analysis/golden-line/ways.py"""
import sys; sys.path.insert(0, 'analysis/golden-line')
from lib import *
from functools import lru_cache
BIG = 32
@lru_cache(None)
def exact(p): return ImageFont.truetype(p, 2048, layout_engine=ImageFont.Layout.BASIC)
@lru_cache(None)
def adv(p, a, b, kern):
    f = exact(p); w = f.getlength(a)
    return (f.getlength(a + b) - f.getlength(b) if kern and b else w) / 2048
def places(t, p, s, kern):
    x = [0.]
    for a, b in zip(t, t[1:] + '\0'): x.append(x[-1] + s * adv(p, a, b if b != '\0' else '', kern))
    return x                                                                   # the last one is the width
@lru_cache(20000)
def glyph(c, p, s, fx): im = Image.new('L', (30, 28), 0); ImageDraw.Draw(im).text((8 + fx, 8), c, 255, font(p, s)); return np.asarray(im).astype(float)
@lru_cache(20000)
def big(c, p, s): im = Image.new('L', (30 * BIG, 28 * BIG), 0); ImageDraw.Draw(im).text((8 * BIG, 8 * BIG), c, 255, font(p, s * BIG)); return np.asarray(im).astype(np.float32)
@lru_cache(50000)
def small(c, p, s, fx, fy): a = np.roll(big(c, p, s), (round(fy * BIG), round(fx * BIG)), (0, 1)); return a.reshape(28, BIG, 30, BIG).mean((1, 3))
def draw(t, p, s, way, kern, fx, fy, pad=8, w=None):
    x = places(t, p, s, kern); W = (w or int(np.ceil(x[-1]))) + 2 * pad + 30; g = np.zeros((28, W))
    for c, u in zip(t, x):
        if c == ' ': continue
        u += fx
        if way == 'E4': i, k = int(np.floor(u + .5)), glyph(c, p, s, 0.)
        elif way == 'E3': i = int(np.floor(u)); k = glyph(c, p, s, round((u - i) * 64) / 64)
        else: i = int(np.floor(u)); k = small(c, p, s, round((u - i) * 16) / 16, fy)
        i += pad - 8; g[:, i:i + 30] = np.minimum(255, g[:, i:i + 30] + k)
    return g, x[-1]
def variants(way): return [(k, fx, fy) for k in (False, True) for fx in (0, .25, .5, .75) for fy in ((0, .25, .5, .75) if way == 'E2' else (0,))]
if __name__ == '__main__':
    L = np.delete(np.fromfile(ONE + 'harvest.rgb', np.uint8).reshape(700, 750, 3), np.arange(8, 750, 15), 1).max(2); T = unit((L[288:300, 378:700] > 25).astype(float)).ravel()
    S = "Art is a diverse range of human activities in creating visual, auditory or performing artifacts – artworks, expressing the author's"
    for p in (FONTS[0], FONTS[6]):
        for way in ('E1', 'E2', 'E3', 'E4'):
            R = []
            for s in range(4, 9):
                for v in variants(way) if way != 'E1' else [(False, 0, 0)]:
                    if way == 'E1': w = width(S, p, s); g = grey(S, p, s, 0, w, 40).astype(float)
                    else:
                        w = places(S, p, s, v[0])[-1]
                        if not 295 <= w <= 350: continue
                        g, w = draw(S, p, s, way, *v, pad=40)
                    if not 295 <= w <= 350: continue
                    top = 8 + font(p, s).getbbox('H')[1]
                    for thr in (0, 10, 30, 60, 110, 160):
                        a = np.pad(g > thr, ((8, 8), (0, 40))); o = outline(a).astype(float); at = [(y, x) for y in range(-4, 5) for x in range(-6, 7)]
                        q = unit(np.array([o[top + 5 + y:top + 17 + y, 40 + x:362 + x] for y, x in at])).reshape(len(at), -1) @ T; i = q.argmax(); R.append((round(float(q[i]), 3), s, round(w, 1), 'kerning' if v[0] else 'no kerning', v[1], v[2], thr) + at[i])
            R.sort(reverse=True); print(os.path.basename(p), way, R[:3], flush=True)
