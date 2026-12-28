"""The best way of ways2.py with its foot line exactly on a pixel edge and nothing free but the limit: HARVEST. python -B analysis/golden-line/ways3.py"""
import sys; sys.path.insert(0, 'analysis/golden-line')
from ways2 import *
FOOT = 16
@lru_cache(None)
def letter(c, p, s):
    """One letter, not fitted to pixels, foot line at the top edge of row FOOT, column 8."""
    im = Image.new('L', (30 * BIG, 28 * BIG), 0); ImageDraw.Draw(im).text((8 * BIG, FOOT * BIG), c, 255, font(p, s * BIG), anchor='ls'); return np.asarray(im).astype(np.float32).reshape(28, BIG, 30, BIG).mean((1, 3))
def step(c, p, s): return int(np.floor(s * adv(p, c, '', False) + .5))
def line(t, p, s, pad=8):
    x = sum(step(c, p, s) for c in t); g = np.zeros((28, x + 2 * pad + 30)); u = pad - 8
    for c in t:
        if c != ' ': g[:, u:u + 30] = np.minimum(255, g[:, u:u + 30] + letter(c, p, s))
        u += step(c, p, s)
    return g, x
def compare(S, T, p, s, thr):
    g, w = line(S, p, s, 40); o = outline(np.pad(g > thr, ((8, 8), (0, 40)))).astype(float); at = [(y, x) for y in range(-4, 5) for x in range(-6, 7)]
    c = [o[8 + FOOT - 8 + y:8 + FOOT + 4 + y, 40 + x:362 + x] for y, x in at]; q = unit(np.array(c)).reshape(len(at), -1) @ T; i = q.argmax(); return round(float(q[i]), 3), w, at[i], c[i]
if __name__ == '__main__':
    T, S = harvest()
    for p in (FONTS[0], FONTS[6], '/usr/share/fonts/TTF/DejaVuSansCondensed.ttf', '/usr/share/fonts/noto/NotoSans-Regular.ttf'):
        for s in range(4, 9):
            if 290 <= line(S, p, s)[1] <= 355: print(os.path.basename(p), s, 'width', line(S, p, s)[1], {k: compare(S, T, p, s, k)[0] for k in (0, 1, 2, 3, 5, 10, 20, 30, 60, 110)}, compare(S, T, p, s, 3)[2])
    o = compare(S, T, FONTS[0], 5, 3)[3] > 0; L = np.delete(np.fromfile(ONE + 'harvest.rgb', np.uint8).reshape(700, 750, 3), np.arange(8, 750, 15), 1).max(2)[288:300, 378:700] > 25
    for x in (0, 107, 214):
        print(); [print(''.join('#' if a and b else 'v' if a else 'd' if b else '.' for a, b in zip(L[y, x:x + 107], o[y, x:x + 107]))) for y in range(12)]
