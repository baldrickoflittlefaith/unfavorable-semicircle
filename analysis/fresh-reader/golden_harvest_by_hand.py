"""The flat pictures of GOLDEN and HARVEST and the figures of the two wiki pages, with
only the pages' own words. First run flat_pixels.py for both videos.
python -B analysis/fresh-reader/golden_harvest_by_hand.py GOLDEN.npz HARVEST.npz OUTFOLDER"""
import sys
import numpy as np
from PIL import Image
G, H, OUT = np.load(sys.argv[1]), np.load(sys.argv[2]), sys.argv[3]
like = lambda a, b: np.corrcoef(np.ravel(a), np.ravel(b))[0, 1]
def rows(p, w, colours=False):
    """likeness of pixels w apart; mean removed for each colour"""
    q = (p.mean(1) if not colours else p).reshape(len(p), -1); q = q - q.mean(0); return float((q[:-w] * q[w:]).sum() / np.sqrt((q[:-w] ** 2).sum() * (q[w:] ** 2).sum()))
print('== GOLDEN ==')
for kind in ('mean', 'med'):
    p = G[kind]; r = np.array([rows(p, w) for w in range(300, 1101)])
    print(kind, 'frames', len(p), '| likeness at 769: %.3f, best at %d, middle of all %.3f' % (
        r[469], 300 + r.argmax(), np.median(r)))
    print('   frames equal to the one before (within 3):', int((abs(np.diff(p, axis=0)).max(1) < 3).sum()),
          ' exactly:', int((np.diff(p, axis=0) == 0).all(1).sum()))
g = G['med'].reshape(769, 769, 3); Image.fromarray(g.round().astype(np.uint8)).save(OUT + '/golden.png')
second = np.zeros((769, 769), bool); second[1::2, 1::2] = True
def share(a, mask, tol=16):
    v = a[mask]; return [round(100 * float((abs(v - n) <= tol).any(1).mean()), 1) for n in (128, 255)]
def part(name, r, c):
    a, s = g[r, c], second[r, c]
    print(name, a.shape, '| share of 128 and 255, first', share(a, ~s), 'second', share(a, s),
          '| lit pixels first %.1f%% second %.1f%%' % tuple(100 * (a.max(2) > 40)[k].mean() for k in (~s, s)))
part('top left     ', slice(0, 376), slice(0, 384)); part('bottom left  ', slice(386, 673), slice(0, 384))
part('bottom right, above 560', slice(386, 560), slice(385, 769)); part('bottom right, 560 on ', slice(560, 673), slice(385, 769))
part('top right    ', slice(0, 359), slice(385, 769))
a = g[0:384, 0:384]; two = a[1::2, 1::2]; one = a[0::2, 0::2]
# laid beside each other
beside = np.concatenate([one, np.full((192, 6, 3), 255), two], 1)
Image.fromarray(beside.round().astype(np.uint8)).resize((390 * 3, 576), 0).save(OUT + '/golden-top-left-two.png')
soft = lambda q: np.array(Image.fromarray(q.max(2).astype(np.uint8)).resize((48, 48), Image.BOX), float)
print('top left: likeness of the two, softened to 48 x 48: %.2f; second against first moved by 5 of 48: %.2f' % (
    like(soft(one), soft(two)), like(soft(one)[:, 5:], soft(two)[:, :-5])))
# the rule 128 -> 0: values within 16 of 128 are moved, then the mixtures of 125 colours compared
q = lambda a: np.digitize(a, (64, 112, 150, 235)); one, two, other = a[:376:2, ::2], a[1:376:2, 1::2], a[:376:2, 1::2]
fr = lambda a: np.bincount((q(a) * [25, 5, 1]).sum(2).ravel(), minlength=125) / a[..., 0].size
to = lambda v: np.where(abs(one - 128) <= 16, v, one)
print('top left: distance from the second picture in the mixture of colours: first as it is %.3f, 128 -> 0 %.3f, 128 -> 255 %.3f; between two parts of the first %.3f' % (
    *(abs(fr(z) - fr(two)).sum() / 2 for z in (one, to(0), to(255))), abs(fr(one) - fr(other)).sum() / 2))

print('== HARVEST ==')
p = H['med']; print('frames', len(p), 'middle number of stray dots', np.median(H['stray']))
r = np.array([rows(p, w) for w in range(100, 1601)]); far = np.array([abs(w - 750 * k) > 5 for w in range(100, 1601) for k in (1,)]) & np.array([abs(w - 1500) > 5 for w in range(100, 1601)])
print('likeness by row length: 749 %.3f, 750 %.3f, 751 %.3f; best elsewhere %.3f at %d; first %d' % (
    r[649], r[650], r[651], r[far].max(), 100 + np.where(far, r, -1).argmax(), 100 + r.argmax()))
w = p.reshape(700, 750, 3)
d = (abs(np.diff(w, axis=1)).max(2) <= 2).mean(0); top = np.sort(np.argsort(-d)[:50]) + 2
print('columns equal to the one before (counted from 1):', top[:4], '...', top[-1], 'all 15 apart:', (np.diff(top) == 15).all())
s, m = H['stray'], H['same']; col = np.arange(len(s)) % 750; rep = (col % 15 == 8) & (s > 2)
oth = (col % 15 != 8) & (s > 2) & (col > 0)
print('repeats with dots', int(rep.sum()), 'all dots the same %.3f; others %.4f' % ((s == m)[rep].mean(), (s == m)[oth].mean()))
less = np.minimum(s, np.r_[0, s[:-1]]); ok = less > 2
for n, k in (('repeats', ok & (col % 15 == 8)), ('other pairs', ok & (col % 15 != 8))):
    print('dots common to both frames, share of the smaller number, %s: %.4f in %d pairs' % (n, m[k].sum() / less[k].sum(), k.sum()))
h = w[:, np.arange(750) % 15 != 8]; print('without them', h.shape)
Image.fromarray(h.round().astype(np.uint8)).save(OUT + '/harvest.png')
r = np.array([rows(h.reshape(-1, 3), k) for k in range(100, 1601)]); print('best row length now', 100 + r.argmax(), round(r.max(), 3))
b = h.mean(2) > 128; print('row 1: white', int(b[0].sum()), 'black', int((~b[0]).sum()))
last = h[699].max(1) > 60; print('row 700 turned and swapped agrees in', int((last[::-1] == ~b[0]).sum()), 'of 700')
np.save(OUT + '/harvest.npy', h)
line = h[286:301, 374:700]; Image.fromarray(line.round().astype(np.uint8)).resize((326 * 5, 75), 0).save(OUT + '/harvest-line.png')
