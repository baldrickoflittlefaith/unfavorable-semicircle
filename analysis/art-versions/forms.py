"""The line of small letters in HARVEST against forms of punctuation and wording. Marks in CHECKS.txt.
python -B analysis/art-versions/forms.py HARVEST.npy     (picture of 700 x 700 from fresh-reader/golden_harvest_by_hand.py)"""
import sys, itertools
import numpy as np
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/'
FONTS = {'LiberationSans': F + 'liberation/LiberationSans-Regular.ttf', 'DejaVuSansCondensed': F + 'TTF/DejaVuSansCondensed.ttf',
         'DejaVuSans': F + 'TTF/DejaVuSans.ttf', 'LiberationSerif': F + 'liberation/LiberationSerif-Regular.ttf'}
FIFTH = F + 'noto/NotoSans-Regular.ttf'
START = 'Art is a diverse range of human activities in creating visual, auditory or performing artifacts'
GO = " expressing the author's imaginative or technical skill, intended to be"
FORMS = {
 'page': START + ' – artworks,' + GO, 'paren': START + ' (artworks),' + GO, 'emdash': START + ' — artworks,' + GO,
 'emdash close': START + '—artworks,' + GO, 'endash close': START + '–artworks,' + GO, 'hyphen': START + ' - artworks,' + GO, 'two hyphens': START + ' -- artworks,' + GO,
 'no dash': START + ' artworks,' + GO, 'comma': START + ', artworks,' + GO, 'colon': START + ': artworks,' + GO,
 'page, no comma': START + ' – artworks' + GO, 'emdash, no comma': START + ' — artworks' + GO, 'two dashes': START + ' – artworks –' + GO,
 'semicolon': START + ' – artworks;' + GO, 'two spaces after': START + ' –  artworks,' + GO, 'two spaces before': START + '  – artworks,' + GO,
 'two spaces both': START + '  –  artworks,' + GO, 'space before comma': START + ' – artworks ,' + GO,
 'note1': START + '[1] – artworks,' + GO, 'note1 no dash': START + '[1] artworks,' + GO, 'note after': START + ' – artworks,[1]' + GO, 'notes 1 2 after': START + ' – artworks,[1][2]' + GO,
 'box': START + ' □ artworks,' + GO, 'two boxes': START + ' □□ artworks,' + GO, 'three boxes': START + ' □□□ artworks,' + GO, 'question mark': START + ' ? artworks,' + GO,
 'wrong encoding endash': START + ' â€“ artworks,' + GO, 'wrong encoding emdash': START + ' â€” artworks,' + GO, 'wrong encoding, a only': START + ' â artworks,' + GO,
 'entity': START + ' &ndash; artworks,' + GO, 'or artworks': START + ' or artworks,' + GO, 'and artworks': START + ' and artworks,' + GO, 'the artworks': START + ' – the artworks,' + GO,
 'comma after auditory': START.replace('auditory or', 'auditory, or') + ' – artworks,' + GO,
 'read, to 2014': 'Art is a diverse range of human activities and the products of those activities; this article focuses primarily on the visual arts, which includes the creation of images',
 'read, from 2014': 'Art is a diverse range of human activities and the products of those activities. In their most general form these activities include the production of works of art, the',
 'read, 2015': 'Art is a diverse range of human activities and the products of those activities, usually involving imaginative or technical skill. In their most general form these activities'}
A, Z = 'Art is a ', ' human activities in creating visual, auditory or performing artifacts' + ' – artworks,' + GO
GAP = {k: A + k + Z for k in ('diverse range of', 'diverse set of', 'diverse group of', 'diverse array of', 'diverse kind of', 'wide range of', 'diverse range', 'diverse ran', 'diverse spectrum of', 'diverse variety of', 'diverse body of', 'very diverse range of', 'diverse range[1] of', 'diverse range of the')}
WIDE, THR, HIGH, DY, DX = np.arange(224, 238.1, .5), (.25, .4, .55), (5, 6, 7), range(-1, 5), range(-3, 4)
def pictures(text, path):
    """every rendering of one text: rows 12, columns 322"""
    f = ImageFont.truetype(path, 64); top, low = f.getbbox('d')[1] + 10, f.getbbox('p')[3] + 10
    W = f.getlength(START); im = Image.new('L', (int(f.getlength(text)) + 8, 100), 0); ImageDraw.Draw(im).text((0, 10), text, 255, f)
    im = im.crop((0, top, im.width, low))
    for w in WIDE:
        n = 340; box = (0, 0, n * W / w, im.height)
        if box[2] > im.width: g = Image.new('L', (int(box[2]) + 1, im.height), 0); g.paste(im, (0, 0))
        else: g = im
        for high in HIGH:
            b = np.asarray(g.resize((n, high), Image.BOX, box=box)) / 255.
            for thr in THR:
                p = np.pad(b > thr, 2); near = np.zeros_like(p)
                for ax, k in ((0, 1), (0, -1), (1, 1), (1, -1)): near |= np.roll(p, k, ax)
                o = (near & ~p).astype(np.float32)
                for dy in DY:
                    c = np.zeros((36, 380), np.float32); c[10 + dy:][:o.shape[0], 10 + 0:][:, :o.shape[1]] = o
                    for dx in DX: yield (float(w), thr, high, dy, dx), c[10:22, 12 - dx:334 - dx]
def scores(text, path, lines, cols=322):
    """best likeness of a text with each line, and where"""
    L = []
    for l in lines: l = l[:, :cols] - l[:, :cols].mean(1, keepdims=True); L.append((l / np.sqrt((l * l).sum())).ravel())
    L = np.array(L, np.float32); best = np.full(len(lines), -1.); at = [None] * len(lines)
    def flush():
        X = np.array(P); X -= X.mean(2, keepdims=True); X = X.reshape(len(P), -1); X /= np.sqrt((X * X).sum(1, keepdims=True)) + 1e-9
        q = X @ L.T
        for j in range(len(lines)):
            i = q[:, j].argmax()
            if q[i, j] > best[j]: best[j] = q[i, j]; at[j] = K[i]
    P, K = [], []
    for k, c in pictures(text, path):
        K.append(k); P.append(c[:, :cols])
        if len(P) == 4000: flush(); P, K = [], []
    if P: flush()
    return best, at
if __name__ == '__main__':
    lit = (np.load(sys.argv[1]).max(2)[288:300, 378:700] > 25).astype(np.float32)
    rng = np.random.default_rng(1); planted = ['page', 'paren', 'emdash', 'note1']; lines = [lit]
    for k in planted:
        c = next(c for p, c in pictures(FORMS[k], FIFTH) if p == (231.0, .25, 5, 1, 0)).copy(); m = rng.random(c.shape) < .1; lines.append(np.where(m, 1 - c, c))
    S = {k: {n: scores(t, p, lines) for n, p in FONTS.items()} for k, t in FORMS.items()}
    val = lambda k, n, j=0: S[k][n][0][j]
    def judge(j, name):
        two = sorted(FONTS, key=lambda n: -val('page', n, j))[:2]
        M = float(np.median([abs(val(k, two[0], j) - val(k, two[1], j)) for k in FORMS]))
        top = {n: max(FORMS, key=lambda k: val(k, n, j)) for n in two}
        left = [k for k in FORMS if not all(val(top[n], n, j) - val(k, n, j) > M for n in two)]
        print('\n== %s: judged in %s and %s, margin %.3f; first: %s; remain: %d %s' % (name, *two, M, top, len(left), left)); return two, M, top, left
    two, M, top, left = judge(0, 'HARVEST')
    print('form'.ljust(26), ' '.join(n.rjust(20) for n in FONTS), '  place (width, threshold, height, down, right) in the best')
    for k in sorted(FORMS, key=lambda k: -max(val(k, n) for n in two)):
        n = max(FONTS, key=lambda n: val(k, n)); print(k.ljust(26), ' '.join(('%.3f' % val(k, n)).rjust(20) for n in FONTS), ' ', S[k][n][1][0])
    ok = 0
    for j, k in enumerate(planted, 1): t = judge(j, 'planted ' + k); ok += all(v == k for v in t[2].values())
    print('\nplanted lines first in both typefaces:', ok, 'of 4')
    print('identified:', ok >= 3 and len(left) == 1)
    print('\n== the opening, first 150 columns')
    G = {k: [scores(t, FONTS[n], [lit], 150)[0][0] for n in two] for k, t in GAP.items()}
    for k, v in sorted(G.items(), key=lambda z: -max(z[1])): print(k.ljust(26), ' '.join('%.3f' % q for q in v), 'better by more than the margin in both' if all(q - b > M for q, b in zip(v, G['diverse range of'])) else '')
