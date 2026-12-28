"""HARVEST's picture followed from the words of its wiki page alone (state of 25 December 2026, before the rewriting).
Nothing here was taken from the project's own programs. Settings that the page did not give are marked CHOSEN.
python -B analysis/fresh-reader/harvest_picture_by_hand.py HARVEST.rgb HARVEST.dots JALVINSACH.rgb SATELLITE.png FONT..."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
rgb, dots, jal, sat = sys.argv[1:5]; fonts = sys.argv[5:]
def like(a, b):
    a = np.ravel(a) - np.mean(a); b = np.ravel(b) - np.mean(b)
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-12))

print('== 1. ROW LENGTH AND REPEATS')
f = np.fromfile(rgb, np.uint8).reshape(-1, 3); v = f.mean(1)
r = {n: like(v[:-n], v[n:]) for n in range(100, 1601)}
print('frames', len(f), '| likeness at 749, 750, 751:', [round(r[n], 3) for n in (749, 750, 751)], '| best', max(r, key=r.get))
away = {n: x for n, x in r.items() if min(abs(n - 750), abs(n - 1500)) > 5}      # CHOSEN: 5 frames on each side left out
print('best away from 750 and 1500:', max(away.items(), key=lambda t: t[1]))
p = f.reshape(700, 750, 3).astype(int)
gap = np.array([np.abs(p[:, c] - p[:, c - 1]).max(1).mean() for c in range(1, 750)])        # mean difference from the column before
same = [c + 2 for c in np.sort(np.argsort(gap)[:50])]                                       # the page gives their number, 50
print('difference from the column before: 50 most alike', round(float(np.sort(gap)[49]), 2), 'at most; the next', round(float(np.sort(gap)[50]), 2), 'of 255 levels')
print('columns equal to the one before:', len(same), same[:4], '...', same[-1], '| all 15 apart:', set(np.diff(same)) == {15})
P = np.delete(p, [c - 1 for c in same], 1); print('picture', P.shape)
w = P.reshape(-1, 3).mean(1); q = {n: like(w[:-n], w[n:]) for n in range(100, 1601)}; print('best row length now', max(q, key=q.get), round(max(q.values()), 3))
n, s = np.fromfile(dots, np.float32).reshape(2, -1); rep = np.zeros(len(f), bool)
for c in same: rep[c - 1::750] = True
ok = s >= 0
print('stray dots in the middle frame', np.median(n), '| shared dots: repeats', round(float(s[ok & rep].mean()), 4), 'in', int((ok & rep).sum()), 'pairs; others', round(float(s[ok & ~rep].mean()), 4), 'in', int((ok & ~rep).sum()))

print('== 2. PARTS'); L = P.max(2); H = L > 50                                   # CHOSEN: a pixel is lit above 50 of 255
wh = P[0].min(1) > 200; bl = P[0].max(1) < 40
print('row 1: white', wh.sum(), 'black', bl.sum(), '| groups', 1 + int((np.diff(wh.astype(int)) != 0).sum()))
back = P[699, ::-1].max(1) > 50; print('row 700 backwards and swapped equals row 1 in', int((~back == wh).sum()), 'of 700; its lit colour', np.median(P[699][P[699].max(1) > 50], 0))
rng = np.random.default_rng(1); print('   best of 10,000 random orders %.1f%%' % (100 * max((rng.permutation(~back) == wh).mean() for _ in range(10000))))
box = P[38:138, 34:152]; within = np.abs(np.diff(box, axis=1)).mean(); across = np.abs(np.diff(box, axis=0)).mean()
print('striped rectangle, rows 39-138, columns 35-152: change along a row %.1f, from row to row %.1f' % (within, across))
for nm, a in (('row 38', P[37, 34:152]), ('row 39', P[38, 34:152]), ('row 138', P[137, 34:152]), ('row 139', P[138, 34:152]), ('column 34', P[38:138, 33]), ('column 35', P[38:138, 34]), ('column 152', P[38:138, 151]), ('column 153', P[38:138, 152])): print('   ', nm, 'median', np.median(a, 0), 'lit %.2f' % (a.max(1) > 20).mean())
hi, lo = box.max(2).ravel(), box.min(2).ravel(); k = np.polyfit(hi, lo, 1); print('   lowest = %.3f x highest + %.1f, spread %.2f' % (*k, np.std(lo - np.polyval(k, hi))))
for a, b, c, d, nm in ((2, 330, 374, 377, 'columns 370-380, rows 2-321: lit share'),): print(nm, [(x, round(float(H[1:321, x - 1].mean()), 2)) for x in range(370, 381)])
print('rows 318-330, left 374 columns / the rest, lit share', [(y, round(float(H[y - 1, :374].mean()), 2), round(float(H[y - 1, 374:].mean()), 2)) for y in range(318, 331)])
print('rows 624-634, lit share, median highest and lowest', [(y, round(float(H[y - 1].mean()), 2), int(np.median(L[y - 1])), int(np.median(P[y - 1].min(1)))) for y in range(624, 635)])
print('rows 696-700', [(y, round(float(H[y - 1].mean()), 2)) for y in range(696, 701)])
print('columns 628-638 in rows 327-627: share under 30 of 255', [(x, round(float((L[326:627, x - 1] < 30).mean()), 2)) for x in range(628, 639)])
tr = P[1:290, 374:]; h = tr.max(2) > 100; red = h & (tr[..., 0] > 100) & (tr[..., 1] < 100) & (tr[..., 2] < 100); white = tr.min(2) > 100
print('top right: lit', int(h.sum()), 'red', int(red.sum()), 'white', int(white.sum()))
ln = L[285:303, 374:] > 25; print('line of text: rows with more than 10 lit', 286 + np.flatnonzero(ln.sum(1) > 10), '| first and last column', 375 + np.flatnonzero(ln[5:12].any(0))[[0, -1]])
empty = 379 + np.flatnonzero(~(L[290:297, 378:] > 25).any(0)); print('   columns without a mark', empty)

print('== 3. MARKS IN JALVINSACH')
J = np.fromfile(jal, np.uint8).reshape(250, 1000, 3); D = J.max(2) >= 50; ring = np.tile(wh, 5)   # CHOSEN: dot = 50 or more
tot = under = 0; mv = []
for y in range(1, 44):
    x = np.flatnonzero(D[y]); sh = [(ring[(x - m) % 700].sum(), abs(m), m) for m in range(-40, 41)] # CHOSEN: 40 to each side
    b = min(sh); sec = min(t[0] for t in sh if abs(t[2] - b[2]) > 3); mv.append(b[2])
    if y < 29: tot += len(x); under += b[0]
    if y in (1, 2, 28): print('   row', y + 1, 'dots', len(x), 'under white in place', int(ring[x % 700].sum()), 'best', int(b[0]), 'at', b[2], 'next best more than 3 away', int(sec))
print('rows 2-29: %d of %d dots under white, %.1f%%; white is %.1f%% of the marks' % (under, tot, 100 * under / tot, 100 * wh.mean())); print('   amounts', mv)

print('== 4. THE SENTENCE')
SAY = "Art is a diverse range of human activities in creating visual, auditory or performing artifacts – artworks, expressing the author's"
wd = open('/usr/share/dict/words').read().split() if __import__('os').path.exists('/usr/share/dict/words') else 'river winter bridge a of to in on the open yellow garden letter stone window under seven music doctor paper as by or simple across market orange history chapter silver travelling mountains perform question building measured sentence ordinary'.split()
wd = [x.lower() for x in wd if x.isalpha() and x.isascii()]; by = {}
for x in wd: by.setdefault(len(x), []).append(x)
def other():                                                   # random words with the same lengths and the same punctuation
    out, t = '', ''
    for c in SAY + ' ':
        if c.isalpha() or c == "'": t += c
        else: out += (rng.choice(by[len(t)]) if len(t) in by else t) + c if t else c; t = ''
    return out.strip()
T = (L[288:300, 374:700] > 25).astype(float)
def draw(t, font, px):                                         # drawn at its small size; outline = the neighbours of the letters
    F = ImageFont.truetype(font, px); im = Image.new('L', (360, 24)); ImageDraw.Draw(im).text((10, 6), t, 255, F)
    a = np.asarray(im) > 90; near = nd.binary_dilation(a, nd.generate_binary_structure(2, 1)); return (near & ~a).astype(float), F.getlength(t)   # CHOSEN: 90
def best(t, fs=None):
    o = (-1,)
    for fo in fs or fonts:
        for px in (5, 6, 7):
            a, wide = draw(t, fo, px)
            if not 290 < wide < 350: continue
            for dy in range(0, 13):
                for dx in range(0, 21):
                    c = a[dy:dy + 12, dx:dx + 326]
                    if c.shape == T.shape: o = max(o, (round(like(c, T), 3), fo.split('/')[-1], px, dy, dx, round(wide, 1)))
    return o
print('length', len(SAY), '| the sentence', best(SAY)); one = [x for x in fonts if x.endswith('DejaVuSans.ttf')]
for nm, t in (('semicolon', SAY.replace('artworks,', 'artworks;')), ('brackets', SAY.replace('– artworks,', '(artworks),')), ('hyphen', SAY.replace('–', '-'))): print('  ', nm, best(t)[:4])
o = sorted((best(other(), one)[0] for _ in range(60)), reverse=True); print('60 random sentences, DejaVu Sans: highest', o[:4])

print('== 5. THE TWO PICTURES AT THE TOP LEFT')
A = H[1:321, :374]; sec = A[0::2, 1::2]; near = (A[1::2, 0::2][:160], A[1::2, 1::2][:160], A[0::2, 0::2]); print('even rows and columns lit %.3f; the three other places %s' % (sec.mean(), [round(float(x.mean()), 3) for x in near]))
first = np.mean(near, 0); un = first == 0; print('first black at %.3f of the places, second lit there %.3f' % (un.mean(), sec[un].mean()))
rect = np.zeros_like(un); rect[16:71, 15:78] = True; use = un & ~rect
f1 = nd.gaussian_filter(np.where(rect, 0, first), 2); s1 = np.where(rect, 0, sec).astype(float)       # CHOSEN: smoothing of 2 places
res = []
from numpy.fft import rfft2, irfft2
n2 = (640, 640); U = rfft2(use.astype(float), n2); Q = nd.gaussian_filter(s1, 0); SU = rfft2(use * s1, n2)
def slide(img, known):                                         # likeness over the used places for every shift
    a = rfft2(img[::-1, ::-1], n2); b = rfft2((img ** 2)[::-1, ::-1], n2); k = rfft2(known[::-1, ::-1].astype(float), n2)
    n = irfft2(U * k, n2); sa = irfft2(U * a, n2); saa = irfft2(U * b, n2); ss = irfft2(SU * k, n2); sab = irfft2(SU * a, n2)
    with np.errstate(all='ignore'): c = (sab - sa * ss / n) / np.sqrt((saa - sa ** 2 / n) * (ss - ss ** 2 / n))
    c[(n < 4000) | ~np.isfinite(c)] = -1; return c             # CHOSEN: 4,000 places at least
for ang in range(-180, 180, 1):
    t = nd.rotate(f1, ang, reshape=True, order=1); kn = nd.rotate(np.ones_like(f1), ang, reshape=True, order=0) > .5; t = np.where(kn, t, 0)
    c = slide(t, kn); j = np.unravel_index(c.argmax(), c.shape); res.append((round(float(c.max()), 3), ang))
res.sort(reverse=True); print('turned copy: best', res[:3], '| more than 5 degrees away', next(x for x in res if abs(x[1] - res[0][1]) > 5))
m = []
for ang in range(-180, 180, 3):
    t = nd.rotate(f1[:, ::-1], ang, reshape=True, order=1); kn = nd.rotate(np.ones_like(f1), ang, reshape=True, order=0) > .5; m.append((round(float(slide(np.where(kn, t, 0), kn).max()), 3), ang))
print('   mirrored, every third degree', max(m))

print('== 6. THE BOTTOM PANEL AND THE SATELLITE PICTURE')
S = np.asarray(Image.open(sat).convert('L')).astype(float); print('satellite picture', S.shape)
B = (L[326:627] < 30).astype(float); g = lambda x: nd.gaussian_filter(x, 3) - nd.gaussian_filter(x, 40)          # CHOSEN: 3 and 40
b, z = g(B)[:, :630], g(S)[:, :630]; print('black areas against brightness, columns 1-630: %.3f' % like(b, z))
def moved(dy, dx):
    y0, y1, x0, x1 = max(0, dy), min(301, 301 + dy), max(0, dx), min(630, 630 + dx); return like(b[y0:y1, x0:x1], z[y0 - dy:y1 - dy, x0 - dx:x1 - dx])
wr = [moved(a, c) for a in range(-120, 121, 12) for c in range(-300, 301, 12) if max(abs(a), abs(c)) >= 36]; print('   %d wrong positions: highest %.3f, spread %.3f' % (len(wr), max(wr), np.std(wr)))
near = max((moved(a, c), a, c) for a in range(-5, 6) for c in range(-5, 6)); print('   best within 5 pixels', near, '| mirrored %.3f %.3f, turned by 180 %.3f' % (like(b[:, ::-1], z), like(b[::-1], z), like(b[::-1, ::-1], z)))

print('== 7. THE DARK BANDS')
R = P[629:699]; d = np.abs(np.diff(R, axis=1)).max(2) >= 6                         # CHOSEN: a jump is 6 levels or more in one colour
pos = [[(d[y, k::6]).sum() for k in range(6)] for y in range(70)]; pos = np.array(pos)
print('jumps', int(d.sum()), '| largest share at one place in six, row by row, median %.2f (one in six is 0.17)' % np.median((pos.max(1) / np.maximum(pos.sum(1), 1))[pos.sum(1) > 12]))
x = d.astype(float); x -= x.mean(1, keepdims=True); W = (np.abs(np.fft.rfft(x, axis=1)) ** 2).mean(0); fr = np.arange(len(W)) / 699; o = np.argsort(W[20:])[::-1][:5] + 20; print('strongest periods', [(round(1 / fr[i], 2), round(W[i] / np.median(W[20:]), 1)) for i in o])
