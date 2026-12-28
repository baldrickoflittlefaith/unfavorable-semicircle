"""HARVEST's sentence drawn in every plain sans and serif typeface installed here that is given on the line: which fits best?
Settings as in harvest_picture_settings.py; sizes 4 to 8 pixels, letters = over 60, 110 or 160 of 255, and drawn without grey levels.
python -B analysis/fresh-reader/harvest_picture_typeface.py HARVEST.rgb FONT..."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
L = np.delete(np.fromfile(sys.argv[1], np.uint8).reshape(700, 750, 3), np.arange(8, 750, 15), 1).max(2); nrm = lambda a: a - a.mean(1, keepdims=True)
T = nrm((L[288:300, 378:700] > 25).astype(float)); T /= np.sqrt((T ** 2).sum()); out = []
SAY = "Art is a diverse range of human activities in creating visual, auditory or performing artifacts – artworks, expressing the author's"
for p in sys.argv[2:]:
    for eng in (ImageFont.Layout.BASIC,):
        for px in range(4, 9):
            F = ImageFont.truetype(p, px, layout_engine=eng); w = F.getlength(SAY)
            if not 300 < w < 345: out.append((0, p.split('/')[-1], px, round(w))); continue
            for hard, thr in ((0, 60), (0, 110), (0, 160), (1, 60)):
                im = Image.new('L', (420, 50)); d = ImageDraw.Draw(im); d.fontmode = '1' if hard else 'L'; d.text((20, 14), SAY, 255, F); a = np.asarray(im) > thr; o = (nd.binary_dilation(a) & ~a).astype(float)
                for y in range(4, 26):
                    for x in range(8, 33):
                        c = nrm(o[y:y + 12, x:x + 322]); out.append((round(float((c * T).sum() / np.sqrt((c * c).sum() + 1e-9)), 3), p.split('/')[-1], px, round(w), 'hard' if hard else 'smooth', thr, y - 14, x - 20))
best = {}
for r in sorted(out, key=lambda r: -r[0]): best.setdefault(r[1], r)
for r in best.values(): print(*r)
print('== THE TWO BEST TYPEFACES AND THE FORMS OF THE LINE (letters = over 60 of 255)')
two = [b for b in sorted(best.values(), key=lambda r: -r[0])[:2]]; path = {p.split('/')[-1]: p for p in sys.argv[2:]}
forms = dict(page=SAY, semicolon=SAY.replace('artworks,', 'artworks;'), brackets=SAY.replace('– artworks,', '(artworks),'), hyphen=SAY.replace('–', '-'), no_comma=SAY.replace('artworks,', 'artworks'), question_mark=SAY.replace('–', '?'), long_dash_no_comma=SAY.replace('– artworks,', '— artworks'))
def at(t, r):
    F = ImageFont.truetype(path[r[1]], r[2], layout_engine=ImageFont.Layout.BASIC); im = Image.new('L', (420, 50)); ImageDraw.Draw(im).text((20, 14), t, 255, F); a = np.asarray(im) > 60; o = (nd.binary_dilation(a) & ~a).astype(float); m = (-1,)
    for y in range(10, 18):
        for x in range(16, 26): c = nrm(o[y:y + 12, x:x + 322]); m = max(m, (float((c * T).sum() / np.sqrt((c * c).sum())), y, x))
    return m[0], o[m[1]:m[1] + 12, m[2]:m[2] + 322]
for n, t in forms.items(): print(n.ljust(20), *['%s %.3f' % (r[1][:14], at(t, r)[0]) for r in two])
real = L[288:300, 378:700] > 25; D = [at(SAY, r)[1] > 0 for r in two]; skip = np.zeros(322, bool); skip[45:60] = True
for r, o in zip(two, D): print(r[1], 'places that differ from the picture, without columns 424-438:', int((o != real)[:, ~skip].sum()), '| by eighths', [int((o != real)[:, k:k + 41][:, ~skip[k:k + 41]].sum()) for k in range(0, 322, 41)])
u = (D[0] != D[1]) & ~skip; print('where the two drawings differ (%d places) the picture follows the first in %d' % (u.sum(), int((D[0] == real)[u].sum())))
