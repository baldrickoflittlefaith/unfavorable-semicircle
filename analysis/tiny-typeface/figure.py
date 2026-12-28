"""The picture for the wiki. python -B analysis/tiny-typeface/figure.py FOLDER_WITH_TTF"""
import sys; sys.path.insert(0, 'analysis/tiny-typeface')
from real import *
F = ImageFont.truetype('/usr/share/fonts/liberation/LiberationSans-Regular.ttf', 40); Z = 11; N = 102; g, v, M = halves(); T = targets(M); T0, S = harvest(); GREY = (190, 190, 190); parts = []
a = g[362:369, 387 + 204:387 + 204 + N].astype(float); parts.append(('GOLDEN, in the video', np.clip(a * [1.4, 4.5, 4.5] + (a.min(2, keepdims=True) > 15) * a.min(2, keepdims=True)[..., [0, 0, 0]] * [3.1, 0, 0], 0, 255)))
def gold(n): r = ringed(CAP, FACES[n], 4); _, y, k = place(r, T)[2]; o = np.roll(marks(r > LIMIT), k - 3, 1)[FOOT - 5 - y:FOOT + 2 - y]; return np.hstack([o, o])[..., None] * np.array(GREY, float)
parts += [('Verdana: likeness 0.921', gold('Verdana')), ('Second best, DejaVu Sans: 0.562', gold('DejaVu Sans'))]
H = np.delete(np.fromfile(ONE + 'harvest.rgb', np.uint8).reshape(700, 750, 3), np.arange(8, 750, 15), 1); parts.append(('HARVEST, in the video', np.clip(H[289:298, 378:378 + N].astype(float) * 1.6, 0, 255)))
def harv2(n): (_, y, x), w, o = harv(S, FACES[n], 5, T0); return o[8 + FOOT - 8 + y + 1:8 + FOOT + y + 2, 40 + x:40 + x + N][..., None] * np.array(GREY, float)
parts += [('Verdana: likeness 0.937', harv2('Verdana')), ('Second best, DejaVu Sans: 0.909', harv2('DejaVu Sans'))]
hs = [p.shape[0] * Z + 64 for _, p in parts]; im = Image.new('RGB', (N * Z + 20, sum(hs) + 8), (24, 24, 24)); d = ImageDraw.Draw(im); y = 0
for (s, p), h in zip(parts, hs): d.text((10, y + 6), s, (235, 235, 235), F); im.paste(Image.fromarray(np.clip(p, 0, 255).astype(np.uint8)).resize((N * Z, p.shape[0] * Z), Image.NEAREST), (10, y + 56)); y += h
im.save('analysis/tiny-typeface/tiny-typeface.png', optimize=True); print(im.size)
