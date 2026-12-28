"""HARVEST's results again, with the settings that were missing from the page and now stand on it. Written apart from the project's other programs.
python -B analysis/fresh-reader/harvest_picture_settings.py HARVEST.rgb JALVINSACH.rgb SATELLITE.png DEPTH_composite.png DejaVuSans.ttf"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
rgb, jal, sat, dep, font = sys.argv[1:6]; rng = np.random.default_rng(1)
P = np.delete(np.fromfile(rgb, np.uint8).reshape(700, 750, 3), np.arange(8, 750, 15), 1).astype(int); L = P.max(2); H = L > 50; wh = P[0].min(1) > 200
print('== PLACES OF THE PARTS (rows and columns from 1; lit = over 50 of 255)')
print('last lit column of rows 2-321 left of the line of text:', max(int(np.flatnonzero(H[y, :378]).max()) + 1 for y in range(1, 321) if H[y, :378].any()), '| last lit row there:', int(np.flatnonzero(H[1:324, :373].any(1)).max()) + 2)
up = (L[327:334] < 30).all(0); dn = (L[617:624] < 30).all(0)
print('columns black in rows 328-334:', int(up.sum()), '| lit there in rows 322-329', [(y, round(float(H[y - 1][up].mean()), 2)) for y in range(322, 330)])
print('columns black in rows 618-624:', int(dn.sum()), '| lit there in rows 624-631', [(y, round(float(H[y - 1][dn].mean()), 2)) for y in range(624, 632)])
for y in (325, 326, 627, 628, 629): z = np.flatnonzero(H[y - 1]); g = max((b - a, a + 2, b) for a, b in zip(z, z[1:])); print('   row', y, 'lit %.2f' % H[y - 1].mean(), '| red, green and blue each under 60 or over 200 in %.2f of the lit pixels' % ((P[y - 1] < 60) | (P[y - 1] > 200)).all(1)[z].mean(), '| longest gap: columns', int(g[1]), 'to', int(g[2]))
for c in (1, 2, 699, 700):
    a = P[326:629, c - 1]; print('   column', c, 'rows 327-629: three colours within 4 levels of each other in %.2f of the rows, median' % (np.ptp(a, axis=1) <= 4).mean(), np.median(a, 0))
print('== STRIPED RECTANGLE, rows 42-136, columns 40-107, where no other picture touches it'); b = P[41:136, 39:107]; hi, lo = b.max(2).ravel(), b.min(2).ravel(); k = np.polyfit(hi, lo, 1)
print('lowest = %.3f x highest + %.1f, spread %.2f' % (*k, np.std(lo - np.polyval(k, hi))))
print('== DEPTH'); D = np.asarray(Image.open(dep).convert('RGBA')).astype(int); ok = D[..., 3] > 0; d = D[..., :3]; e = np.abs(P[:172] - d).max(2)
print('pixels', int(ok.sum()), 'largest difference', int(e[ok].max())); lit = ok & (d.max(2) > 30); w = []
for _ in range(200):
    y, x = int(rng.integers(0, 528)), int(rng.integers(20, 680)); q = np.roll(P, (-y, -x), (0, 1))[:172]; w.append((np.abs(q - d).max(2)[lit] <= 12).mean())
print('not black', int(lit.sum()), 'in 200 wrong places at most %.3f' % max(w))
print('== MARKS IN JALVINSACH, columns that the 700 marks cover once'); J = np.fromfile(jal, np.uint8).reshape(-1, 3); D = J.max(1) >= 50; tot = und = 0; A = []; same = 0
for r in range(1, 44):
    s = [(int(D[r * 1000 + m:r * 1000 + m + 700][wh].sum()), abs(m), m) for m in range(-40, 41)]; b = min(s); A.append(b[2])
    if r < 29:
        x = D[r * 1000 + b[2]:r * 1000 + b[2] + 700]; tot += int(x.sum()); und += b[0]
        c3 = {min((int((J[r * 1000 + m:r * 1000 + m + 700, c] >= 50)[wh].sum()), abs(m), m) for m in range(-40, 41))[2] for c in range(3)}; same += c3 == {b[2]}
    if r == 1: print('   row 2: dots', int(D[1000:1700].sum()), 'under white in place', [t[0] for t in s if t[2] == 0], 'at the best place', b[0], 'moved by', b[2], '; one pixel away', [t[0] for t in s if abs(t[2] - b[2]) == 1])
print('rows 2-29: %d of %d, %.1f%%; the three colours alone give the same place in %d of 28 rows; amounts of rows 2-44 from %d to %d' % (und, tot, 100 * und / tot, same, min(A), max(A)))
print('== THE SENTENCE: DejaVu Sans, 5 pixels, letters = over 60 of 255, outline = the 4 neighbours, row averages removed')
SAY = "Art is a diverse range of human activities in creating visual, auditory or performing artifacts – artworks, expressing the author's"
T = (L[288:300, 378:700] > 25).astype(float); nrm = lambda a: a - a.mean(1, keepdims=True); T0 = nrm(T); T0 /= np.sqrt((T0 ** 2).sum())
F = ImageFont.truetype(font, 5, layout_engine=ImageFont.Layout.BASIC)
def score(t):
    im = Image.new('L', (420, 40)); ImageDraw.Draw(im).text((20, 14), t, 255, F); a = np.asarray(im) > 60; o = (nd.binary_dilation(a) & ~a).astype(float); m = (-1,)
    for y in range(8, 22):
        for x in range(12, 29):
            c = nrm(o[y:y + 12, x:x + 322]); m = max(m, (round(float((c * T0).sum() / np.sqrt((c * c).sum() + 1e-9)), 3), y - 14, x - 20))
    return m
print('length', len(SAY), 'width %.0f pixels' % F.getlength(SAY)); print('the sentence', score(SAY))
for n, t in (('semicolon for the comma', SAY.replace('artworks,', 'artworks;')), ('today, in brackets', SAY.replace('– artworks,', '(artworks),')), ('hyphen', SAY.replace('–', '-')), ('no dash', SAY.replace(' –', '')), ('without "ge o"', SAY.replace('range of', 'ran   f')), ('wording before 25 December 2015', (SAY[:51] + 'and the products of those activities; this article focuses primarily on the visual arts, which')[:131])): print('  ', n, score(t))
wd = {}; [wd.setdefault(len(x), []).append(x) for x in open('analysis/fresh-reader/harvest_picture_words.txt').read().split()]
def other():
    o = t = ''
    for c in SAY + ' ':
        if c.isalpha(): t += c
        else: o += (str(rng.choice(wd[len(t)])) if t else '') + c; t = ''
    return o.strip()
o = [score(other())[0] for _ in range(200)]; print('200 sentences of random words of the same lengths: highest %.3f, mean %.3f' % (max(o), np.mean(o)))
im = Image.new('L', (420, 40)); ImageDraw.Draw(im).text((20, 14), SAY, 255, F); q = score(SAY); a = np.asarray(im) > 60; O = (nd.binary_dilation(a) & ~a)[14 + q[1]:26 + q[1], 20 + q[2]:342 + q[2]]
print('drawn marks in columns 426-436:', int(O[:, 47:58].sum()), 'in the picture', int(T[:, 47:58].sum())); z = [(ch, 379 - q[2] + F.getlength(SAY[:i])) for i, ch in enumerate(SAY)]; print('   letters there:', ''.join(ch for ch, x in z if 425 <= x < 436), '| last letter ends at column %.0f' % (379 - q[2] + F.getlength(SAY)))
np.save(sys.argv[6], np.stack([T, O.astype(float)])) if len(sys.argv) > 6 else None
print('== THE BOTTOM PANEL: black = all colours under 30; without the specks (over 30% of 11 x 11 pixels with blue over 127), columns 633 on and rows 327-330')
B = P[326:627].astype(float); bk = (B.max(2) < 30).astype(float); use = nd.uniform_filter((B[..., 2] > 127).astype(float), 11) < .3; use[:, 632:] = False; use[:4] = False
S = np.asarray(Image.open(sat).convert('RGB')).astype(float); wat = S[..., 2] > S[..., 0]; dry = ~nd.binary_dilation(wat, iterations=6)
def loc(a, m): f = lambda s: nd.gaussian_filter(a * m, s) / np.maximum(nd.gaussian_filter(m.astype(float), s), 1e-3); return f(1.5) - f(25)
def cut(a, dy, dx): return a[max(0, dy):301 + min(0, dy), max(0, dx):700 + min(0, dx)]
X = loc(bk, use)
for nm, m in (('all', np.ones_like(dry)), ('dry land only', dry)):
    Y = loc(S[..., 1], m); v = lambda dy, dx: (lambda u: np.corrcoef(cut(X, dy, dx)[u], cut(Y, -dy, -dx)[u])[0, 1] if u.sum() > 2000 else np.nan)(cut(use, dy, dx) & cut(m, -dy, -dx))
    r = np.array([v(y, x) for y in range(-100, 101, 10) for x in range(-300, 301, 15) if y * y + x * x >= 900]); print(nm, int((use & m).sum()), 'pixels, likeness %.3f; %d wrong positions at most %.3f' % (v(0, 0), np.isfinite(r).sum(), np.nanmax(r)), '| best within 6 pixels', max((round(v(y, x), 3), y, x) for y in range(-6, 7) for x in range(-6, 7)))
print('== DARK BANDS: a jump = 3 levels in red or green from pixel to pixel, and between the averages of 4 pixels on each side'); R = P[629:699, :, :2].astype(float)
j = np.array([(r, c) for r in range(70) for c in range(4, 697) if np.abs(R[r, c] - R[r, c - 1]).max() >= 3 and np.abs(R[r, c:c + 4].mean(0) - R[r, c - 4:c].mean(0)).max() >= 3])
n = np.bincount((j[:, 0] + j[:, 1]) % 6, minlength=6); t = max(np.bincount((j[:, 1] + rng.integers(0, 6, 70)[j[:, 0]]) % 6, minlength=6).max() for _ in range(2000)); print(len(j), 'jumps, by place in six', n, 'highest share %.2f, in 2,000 trials %.2f' % (n.max() / len(j), t / len(j)))
