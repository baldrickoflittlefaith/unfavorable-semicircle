"""Draws sentence.png, panel.png, panel-maps.png, rows.png, marks-rows.png and marks-writing.png for HARVEST's page.
python -B analysis/harvest-page/v2/figures.py      (from the project folder; needs numpy, scipy, matplotlib, pillow)"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
sys.path.insert(0, 'analysis/shorter-pages'); import kit
O = 'analysis/harvest-page/v2/'
P = np.delete(np.fromfile('viewer/composites/one-offs/harvest.rgb', np.uint8).reshape(700, 750, 3), np.arange(8, 750, 15), 1)
def put(im, a, x, y, k): kit.put(im, a, x, y, a.shape[1] * k, a.shape[0] * k)
# 1. the line of text, in four pieces, above the same words drawn by this project
SAY = "Art is a diverse range of human activities in creating visual, auditory or performing artifacts – artworks, expressing the author's"
F = ImageFont.truetype('/usr/share/fonts/TTF/DejaVuSans.ttf', 5, layout_engine=ImageFont.Layout.BASIC)
t = Image.new('L', (420, 40)); ImageDraw.Draw(t).text((20, 14), SAY, 255, F); a = np.asarray(t) > 60; o = (nd.binary_dilation(a) & ~a)
o = o[13:22, 20:344]; real = P[289:298].astype(float)[:, 378:700]; real = np.where(real.max(2, keepdims=True) > 25, 70 + real * 1.3, 0); real = np.pad(real, ((0, 0), (0, 2), (0, 0)))
im, d = kit.sheet(1390); words = []; at = 0
for w in SAY.split(' '): words.append((F.getlength(SAY[:at]) + F.getlength(w) / 2, w)); at += len(w) + 1
for i in range(4):
    y = 60 + i * 332; c = slice(i * 81, (i + 1) * 81)
    if not i: kit.words(d, 14, y - 18, 'In the picture', kit.DIM, 34)
    put(im, real[:, c], 14, y, 12); put(im, np.where(o[:, c, None], np.array([255, 138, 61]), 0), 14, y + 116, 12)
    for x, w in words:
        if i * 81 <= x < (i + 1) * 81: L = kit.font(34).getlength(w); kit.words(d, min(max(14, 14 + (x - i * 81) * 12 - L / 2), 986 - L), y + 266, w, kit.INK, 34)
    if not i: d.rectangle([14 + 47 * 12, y - 4, 14 + 58 * 12, y + 112], outline=kit.BLUE, width=5)
    if not i: kit.words(d, 14 + 47 * 12, y - 18, 'empty: "ge o"', kit.BLUE, 34)
im.save(O + 'sentence.png', optimize=True)
# 2. the bottom panel beside the satellite picture
B = P[326:627].astype(float); S = np.asarray(Image.open('analysis/harvest-place/satellite-cut.png').convert('RGB')).astype(float)
bk = (B.max(2) < 30).astype(float); use = nd.uniform_filter((B[..., 2] > 127).astype(float), 11) < .3; use[:, 632:] = False; use[:4] = False
def loc(z, m): f = lambda s: nd.gaussian_filter(z * m, s) / np.maximum(nd.gaussian_filter(m.astype(float), s), 1e-3); return f(3) - f(25)
def shade(z, m): z = z / z[m].std(); v = np.clip(128 + 60 * z, 0, 255)[..., None].repeat(3, 2); return np.where(m[..., None], v, np.array([24, 44, 78]))
im, d = kit.sheet(4 * 494); parts = (('HARVEST, rows 327 to 626', B), ('Satellite picture, north at the top', np.clip(S * 2.2, 0, 255)), ('HARVEST: black areas, drawn light', shade(loc(bk, use), use)), ('Satellite picture: bright land', shade(loc(S[..., 1], np.ones_like(use)), use)))
for i, (n, z) in enumerate(parts): y = i * 494 + 52; kit.words(d, 14, y - 12, n, kit.INK, 38); kit.put(im, z[:300], 14, y, 972, 417)
y = 494 + 52; k = 972 / 700; d.rectangle([24, y + 350, 24 + 2000 / 15.7 * k + 8, y + 410], fill='#0c0c0c'); d.line([28, y + 400, 28 + 2000 / 15.7 * k, y + 400], fill=kit.INK, width=6); kit.words(d, 34, y + 388, '2 km', kit.INK, 36)
im.crop((0, 0, 1000, 988)).save(O + 'panel.png', optimize=True); im.crop((0, 988, 1000, 1976)).save(O + 'panel-maps.png', optimize=True)
# 3. the coloured rows above and below the bottom panel
im, d = kit.sheet(980); kit.words(d, 14, 44, 'Rows 319 to 332, columns 360 to 419', kit.INK, 36); put(im, P[318:332, 359:419], 60, 60, 15); kit.words(d, 14, 334, 'Rows 619 to 632, columns 596 to 655', kit.INK, 36); put(im, P[618:632, 595:655], 60, 350, 15)
kit.words(d, 14, 624, 'Rows 619 to 632, columns 1 to 60', kit.INK, 36); put(im, P[618:632, :60], 60, 640, 15)
for y0, r0, r1 in ((60, 325, 326), (350, 627, 629), (640, 627, 629)):
    b = 319 if r0 == 325 else 619; d.line([44, y0 + (r0 - b) * 15, 44, y0 + (r1 - b + 1) * 15], fill=kit.BLUE, width=10)
kit.words(d, 14, 900, 'Blue bar: the colored rows', kit.BLUE, 36); im = im.crop((0, 0, 1000, 925)); im.save(O + 'rows.png', optimize=True)
# 4. the drawing of the marks in two parts: HARVEST's rows, and the writing of the third channel
im = Image.open('analysis/harvest-marks/marks.png'); im.crop((0, 0, 1000, 1390)).save(O + 'marks-rows.png', optimize=True); im.crop((0, 1390, 1000, im.height)).save(O + 'marks-writing.png', optimize=True)
