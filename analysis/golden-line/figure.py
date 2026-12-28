"""The picture for the wiki. python -B analysis/golden-line/figure.py"""
import sys; sys.path.insert(0, 'analysis/golden-line')
from verdana import *
g, v, M = halves(); Z = 11; n = 102; x0 = 387; F = ImageFont.truetype('/usr/share/fonts/liberation/LiberationSans-Regular.ttf', 20); parts = []
a = g[362:369, x0 + 204:x0 + 204 + n].astype(float); parts.append(('The video: rows 363 to 369, two rounds of the line, brightened. Red: stripes', np.clip(a * [1.4, 4.5, 4.5] + (a.min(2, keepdims=True) > 15) * a.min(2, keepdims=True)[..., [0, 0, 0]] * [3.1, 0, 0], 0, 255)))
r = np.hstack([round_of(SAY)] * 2)[FOOT - 5:FOOT + 2]; grayrgb = lambda m, c: m[..., None] * np.array(c, float)
parts.append(('Drawn: THERE IS ALWAYS MORE, outlines only', grayrgb(np.hstack([marks(round_of(SAY) > LIMIT)] * 2)[FOOT - 5:FOOT + 2], (190, 190, 190))))
parts.append(('The same drawing: the letters inside the outlines', grayrgb(np.clip(r / 150, 0, 1), (120, 230, 120))))
t = 'ALIKE IS SIGNED BEEN '; k = vfit(t, targets(M))[2]; parts.append(('Drawn: the best of 1,200 other phrases, ALIKE IS SIGNED BEEN, outlines only', grayrgb(np.hstack([np.roll(marks(round_of(t) > LIMIT), k[2] - 3, 1)] * 2)[FOOT - 5:FOOT + 2], (190, 190, 190))))
H = 7 * Z + 34; im = Image.new('RGB', (n * Z + 20, H * len(parts) + 8), (24, 24, 24)); d = ImageDraw.Draw(im)
for i, (s, p) in enumerate(parts): d.text((10, i * H + 6), s, (235, 235, 235), F); im.paste(Image.fromarray(np.clip(p, 0, 255).astype(np.uint8)).resize((n * Z, 7 * Z), Image.NEAREST), (10, i * H + 32))
im.save('analysis/golden-line/golden-line-video-and-drawing.png', optimize=True); print(im.size)
