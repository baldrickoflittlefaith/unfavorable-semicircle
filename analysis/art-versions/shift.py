"""Does another typeface alone move the end of the line? See ADDITION in CHECKS.txt.
python -B analysis/art-versions/shift.py HARVEST.npy"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'analysis/art-versions')
import forms as m
T = m.FORMS['page']; F = m.F
def r(a, b):
    a = a - a.mean(1, keepdims=True); b = b - b.mean(1, keepdims=True); return float((a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-9))
def direct(path, size, thr=110):
    f = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.BASIC); im = Image.new('L', (420, 20), 0); d = ImageDraw.Draw(im); d.text((3, 4), T, 255, f)
    p = np.asarray(im) > thr; near = np.zeros_like(p)
    for ax, k in ((0, 1), (0, -1), (1, 1), (1, -1)): near |= np.roll(p, k, ax)
    o = near & ~p; top = np.flatnonzero(o.sum(1) > 10)[0]; w = f.getlength(m.START)
    return np.pad(o, ((3, 12), (0, 0)))[top + 1:top + 13, 2:324].astype(np.float32), w
lines = [('HARVEST', (np.load(sys.argv[1]).max(2)[288:300, 378:700] > 25).astype(np.float32))]
for n in ('liberation/LiberationSans-Regular', 'liberation/LiberationSerif-Regular', 'noto/NotoSans-Regular', 'noto/NotoSerif-Regular', 'TTF/DejaVuSans', 'TTF/DejaVuSansCondensed', 'TTF/DejaVuSerif', 'TTF/DejaVuSerifCondensed'):
    if os.path.exists(F + n + '.ttf'): lines.append((n.split('/')[1], next(c for p, c in m.pictures(T, F + n + '.ttf') if p == (230.0, .25, 5, 1, 0)).copy()))
for n in ('liberation/LiberationSans-Regular', 'TTF/DejaVuSansCondensed'):
    for size in (5, 6): c, w = direct(F + n + '.ttf', size); lines.append(('%s direct %d (opening %.0f wide)' % (n.split('/')[1], size, w), c))
for judge in ('LiberationSans', 'DejaVuSansCondensed'):
    print('== judged with', judge); q, at = m.scores(T, m.FONTS[judge], [l for _, l in lines], 230); at = [tuple(a) for a in at]
    pic = {}
    for p, c in m.pictures(T, m.FONTS[judge]):
        if p in at: pic[p] = c.copy()
    for (name, l), fit, a in zip(lines, q, at):
        s = {k: r(np.roll(pic[a], k, 1)[:, 236:], l[:, 236:]) for k in range(-6, 7)}; b = max(s, key=s.get)
        print('%-52s first 230 columns %.3f | end: in place %.3f, best %.3f at %+d' % (name, fit, s[0], s[b], b), '(itself)' if name.split('-')[0] == judge or name == judge else '')
