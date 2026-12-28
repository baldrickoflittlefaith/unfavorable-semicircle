"""The end of HARVEST's line of small letters. The scale is fixed on the first 230 columns; then
different endings are drawn at that same scale and compared in the last 90 columns only.
python -B analysis/fresh-reader/harvest_sentence_end.py HARVEST.npy FONT"""
import sys, itertools
import numpy as np
from PIL import Image, ImageDraw, ImageFont
h = np.load(sys.argv[1]).max(2); lit = (h[288:300, 378:700] > 25).astype(float); FONT = sys.argv[2]
f = ImageFont.truetype(FONT, 64); top, low = f.getbbox('d')[1] + 10, f.getbbox('p')[3] + 10
def field(text, scale, shift, thr=.25, high=5, dy=1):
    """scale: pixels of the picture for one of the drawing"""
    w = int(f.getlength(text)); im = Image.new('L', (int(400 / scale), 100), 0); ImageDraw.Draw(im).text((0, 10), text, 255, f)
    a = np.asarray(im.crop((0, top, im.width, low)).resize((400, high), Image.BOX, box=None)) / 255. > thr
    p = np.pad(a, 2); n = np.zeros_like(p)
    for ax, k in ((0, 1), (0, -1), (1, 1), (1, -1)): n |= np.roll(p, k, ax)
    c = np.zeros((28, 440)); g = (n & ~p).astype(float); c[8 + dy:][:g.shape[0], 8 + shift:][:, :g.shape[1]] = g[:, :440 - 8 - shift]
    return c[8:-8, 10:332]
def r(a, b):
    a = a - a.mean(1, keepdims=True); b = b - b.mean(1, keepdims=True)
    return (a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-9)
START = 'Art is a diverse range of human activities in creating visual, auditory or performing artifacts'
W = f.getlength(START)
fit = max((r(field(START, s, d, t, k, y)[:, :230], lit[:, :230]), s, d, t, k, y)
          for s in np.arange(225, 260, .5) / W for d in (-1, 0, 1, 2) for t in (.2, .3, .4) for k in (5, 6) for y in (0, 1, 2))
q, s, d, t, k, y = fit
print('first 230 columns: likeness %.3f, one letter %.3f columns wide on average, the word artifacts ends at column %.0f' % (q, s * W / len(START), 379 + d + s * W))
ends = {}
def end(name, tail):
    im = field(START + tail, s, d, t, k, y); b = -1
    for m in (0, -1, 1): b = max(b, r(np.roll(im, m, 1)[:, 232:], lit[:, 232:]))
    ends[name] = b; return b
AFTER = ["expressing the author's imaginative or technical skill", 'expressing the authors imaginative or technical skill']
for a, b, c in itertools.product((' – artworks', ' - artworks', ' — artworks', ' (artworks)', '– artworks', ', artworks', ' artworks', '', ' —artworks', '— artworks', '—artworks', ' -- artworks', ' –artworks', ' –  artworks'), (', ', ' ', ' – ', ',', '; ', '  '), AFTER): end(a + b + c, a + b + c)
for n, v in sorted(ends.items(), key=lambda z: -z[1])[:12]: print('%.3f' % v, repr(n))
rng = np.random.default_rng(3); own = 'river bridge winter harbour letters copper garden museum opens slowly before another country people water island history engine'.split()
c = sorted((end('x', ' ' + ' '.join(rng.permutation(own))) for _ in range(500)), reverse=True)
print('500 endings of other words: best %.3f, middle %.3f' % (c[0], c[250]))
b = max((n for n in ends if n != 'x'), key=ends.get); im = field(START + b, s, d, t, k, y)
last = max(j for j in range(1, len(b) + 1) if d + s * f.getlength(START + b[:j]) <= 324); print('text up to the last column:', repr(START + b[:last]))

for name, u in (('the page', START + " – artworks, expressing the author's"), ('best', START + b)):
    print('whole line at this scale, %s: %.3f' % (name, max(r(field(u, s, d + m, t, k, y), lit) for m in (-1, 0, 1))))
im = field(START + b, s, d, t, k, y)
print('by 40 columns:', [round(float(r(im[:, j:j + 40], lit[:, j:j + 40])), 2) for j in range(0, 320, 40)])
e = lambda n: 379 + d + s * f.getlength(START[:n])
print('columns of the letters without a mark in the video:', [(START[n], round(e(n))) for n in range(len(START)) if 424 < e(n) < 437])
dash = 379 + d + s * f.getlength(START + ' '); print('the dash is drawn at columns %.0f to %.0f; the marks there:' % (dash, dash + s * f.getlength('—')))
for row in lit[2:9, 226:244]: print('   ', ''.join('#' if q else '.' for q in row))

page = field(START + " – artworks, expressing the author's imaginative", s, d, t, k, y)
print("the page's ending, moved sideways by columns:", {m: round(float(r(np.roll(page, m, 1)[:, 236:], lit[:, 236:])), 3) for m in range(-4, 5)})
