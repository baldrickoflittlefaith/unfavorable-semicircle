"""The forms drawn directly at 5 to 7 pixels. See SECOND ADDITION in CHECKS.txt.
python -B analysis/art-versions/direct.py HARVEST.npy"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'analysis/art-versions')
import forms as m
FONTS = dict(m.FONTS, NotoSans=m.FIFTH)
def draw(text, path, size, hard, thr):
    f = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.BASIC); im = Image.new('L', (700, 40), 0); d = ImageDraw.Draw(im)
    d.fontmode = '1' if hard else 'L'; d.text((20, 14), text, 255, f); p = np.asarray(im) > thr; near = np.zeros_like(p)
    for ax, k in ((0, 1), (0, -1), (1, 1), (1, -1)): near |= np.roll(p, k, ax)
    return (near & ~p).astype(np.float32), 14 + f.getbbox('d')[1]
def norm(a): a = a - a.mean(-1, keepdims=True); a = a.reshape(*a.shape[:-2], -1); return a / (np.sqrt((a * a).sum(-1, keepdims=True)) + 1e-9)
def best(text, L, thrs, detail=False):
    out = [(-1,)] * len(L)
    for n, p in FONTS.items():
        for size in (5, 6, 7):
            for hard in (False, True):
                for thr in thrs[:1] if hard else thrs:
                    o, top = draw(text, p, size, hard, thr); at = [(y, x) for y in range(-4, 5) for x in range(-4, 5)]
                    q = norm(np.array([o[top - 2 + y:top + 10 + y, 20 + x:342 + x] for y, x in at])) @ L.T
                    for j in range(len(L)):
                        i = q[:, j].argmax(); out[j] = max(out[j], (round(float(q[i, j]), 3), n, size, 'hard' if hard else 'smooth', thr) + at[i])
    return out
lit = (np.load(sys.argv[1]).max(2)[288:300, 378:700] > 25).astype(np.float32); rng = np.random.default_rng(1); planted = ['page', 'paren', 'emdash', 'note1']; P = []
for k in planted:
    o, top = draw(m.FORMS[k], FONTS['LiberationSans'], 6, False, 110); c = o[top - 2:top + 10, 20:342]; P.append(np.where(rng.random(c.shape) < .1, 1 - c, c))
R = {k: best(t, norm(np.array([lit])), (60, 110, 160))[0] for k, t in m.FORMS.items()}
for k, v in sorted(R.items(), key=lambda z: -z[1][0]): print(k.ljust(26), *v)
C = {k: best(t, norm(np.array(P)), (60, 160)) for k, t in m.FORMS.items()}; ok = 0
for j, k in enumerate(planted):
    s = sorted(C, key=lambda f: -C[f][j][0]); ok += s[0] == k; print('planted', k, '| first three:', [(f, C[f][j][0]) for f in s[:3]])
s = sorted(R.values(), key=lambda v: -v[0]); print('mark a:', s[0][0] > .522, '| mark b lead: %.3f' % (s[0][0] - s[1][0]), '| mark c: %d of 4' % ok)
