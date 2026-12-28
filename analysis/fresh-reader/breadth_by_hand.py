"""The shape of BREADTH and its second picture with only the words of the page. FOLDER holds BREADTH0.rgb and BREADTH1.rgb, one colour a frame (the mean of all pixels):
ffmpeg -nostdin -i VIDEO -vf scale=1:1:flags=area -pix_fmt rgb24 -f rawvideo BREADTHn.rgb       python -B breadth_by_hand.py FOLDER [PICTURE.png]"""
import sys, warnings
import numpy as np
v = [np.fromfile('%s/BREADTH%d.rgb' % (sys.argv[1], n), np.uint8).reshape(-1, 3).astype('f4') for n in (0, 1)]; f = np.concatenate(v); mid = np.array((110, 107, 109.))
print('frames', [len(a) for a in v]); r = np.linalg.norm(f - mid, axis=1); LAST = 258608; print('middle value of the colours', np.median(f, 0))
bins = (0, 30, 40, 60, 78, 95, 140)
for name, x in (('all frames', r), ('up to frame 258,608 of BREADTH 0', r[:LAST + 1]), ('after it, the model alone', r[LAST + 1:])): print('%s, share by distance %s:' % (name, bins), *('%.1f%%' % (100 * q / len(x)) for q in np.histogram(x, bins)[0]), '| farther than 95: %d of %d' % ((x > 95).sum(), len(x)))
m = r[LAST + 1:]; h, e = np.histogram(m, np.arange(0, 100, 1)); vol = h / (4 / 3 * np.pi * (e[1:] ** 3 - e[:-1] ** 3)); print('points in a cubic level at 10, 17, 25, 49, 74, 87 levels:', *('%.4f' % vol[k] for k in (10, 17, 25, 49, 74, 87)))
for n, a in enumerate(v): same = np.r_[False, (a[1:] == a[:-1]).all(1)]; k = np.arange(len(a)) % 90; s = np.array([same[k == j].mean() for j in range(90)]); w = np.sort(np.argsort(s)[-15:]); print('BREADTH %d: the 15 places of equal frames' % n, *w, '| equal %.0f%%, elsewhere %.0f%%' % (100 * s[w].mean(), 100 * np.delete(s, w).mean()))
entry = lambda n: (102 * np.asarray(n) + 414) // 90                                                  # the page: the place in the list that frame n holds
print('entries shown by the first and the last frame of one video:', entry(0), entry(788570), '| 1,376 x 1,299 =', 1376 * 1299, '= 96 x', 1376 * 1299 / 96)
def corners(a):                                                                                     # six entries a face, corners 1 2 3 3 4 1; those left out are taken from their repeats
    e = entry(np.arange(len(a))); L = np.full((e[-1] + 7, 3), np.nan, 'f4'); L[e] = a; L = L[:len(L) // 6 * 6].reshape(-1, 6, 3); c = np.full((len(L), 4, 3), np.nan, 'f4')
    for q, w in enumerate(((0, 5), (1,), (2, 3), (4,))): c[:, q] = np.nanmean(L[:, w], 1) if len(w) > 1 else L[:, w[0]]
    return c
warnings.simplefilter('ignore')
C = corners(v[1]); print('faces in BREADTH 1', len(C), '| all four corners known %.0f%%' % (100 * np.isfinite(C).all((1, 2)).mean())); axis = np.array((110, 107.))
def turned(c, k): z = np.radians(k); x, y = c[..., 0] - axis[0], c[..., 1] - axis[1]; return np.stack([x * np.cos(z) - y * np.sin(z) + axis[0], x * np.sin(z) + y * np.cos(z) + axis[1], c[..., 2]], -1)
best = {}
for angle in (-24, -22.5, -21.2, 21.2, 22.5, 24): d = np.linalg.norm(turned(C[:-1], angle) - C[1:], axis=2); best[angle] = [np.nanmedian(np.where(np.arange(len(d)) % 16 == j, np.nanmean(d, 1), np.nan)) for j in range(16)]
a = min((22.5, -22.5), key=lambda z: np.median(best[z])); print('turn by %.1f degrees from one face to the next, typical miss after face 0 to 15 of sixteen:' % a, *('%.1f' % z for z in best[a])); start = (int(np.argmax(best[a])) + 1) % 16
print('a ring begins at face', start, '| typical miss inside a ring for other turns:', *('%g: %.1f' % (k, np.median(q)) for k, q in best.items()))
def explained(C, start, steps, axis=(0, 1), long=16):                                                     # share of the spread that one edge, turned in equal steps, accounts for
    c = C[start:]; c = c[:len(c) // long * long].reshape(-1, long, 4, 3) - mid.astype('f4'); o = 3 - sum(axis); c = c[..., [*axis, o]]; z = np.radians(sign * 360 / steps * np.arange(long))[None, :, None]
    x = c[..., 0] * np.cos(z) - c[..., 1] * np.sin(z); y = c[..., 0] * np.sin(z) + c[..., 1] * np.cos(z); q = np.stack([x, y, c[..., 2]], -1); m = np.nanmean(q, 1, keepdims=True)
    return 100 * (1 - np.nansum((q - m) ** 2) / np.nansum((c - np.nanmean(c, (0, 1, 2))) ** 2))
sign = max((1, -1), key=lambda k: [globals().__setitem__('sign', k), explained(C, start, 16)][1])
print('rings of 15 or 17 faces, each with its own edge, best beginning (the page does not say that this is meant): %.1f%%, %.1f%%' % tuple(max(explained(C, s, k, long=k) for s in range(k)) for k in (15, 17)))
print('share of the spread explained by an edge turned in equal steps, rings of 16 faces:', *('%d steps %.1f%%' % (k, explained(C, start, k)) for k in (15, 16, 17)), '| other axes: red %.1f%%, green %.1f%%' % (explained(C, start, 16, (1, 2)), explained(C, start, 16, (0, 2))))
A = corners(v[0]); d = np.nanmean(np.linalg.norm(turned(A[:-1], a) - A[1:], axis=2), 1); k = np.arange(len(d)); late = k > 50000
z = [np.nanmedian(d[late & (k % 16 == j)]) for j in range(16)]; print('BREADTH 0 after face 50,000: a ring begins at face', (int(np.argmax(z)) + 1) % 16)
s = v[0][:LAST + 1]; hi, lo, md = s.max(1), s.min(1), np.median(s, 1); clear = hi - lo > 12
hue = np.full(len(s), -1); two = clear & (hi - md < 3); one = clear & (md - lo < 3); hue[one] = 2 * s[one].argmax(1); hue[two] = 2 * s[two].argmin(1) + 1     # six hues: one number high, or two
print('frames before the change that are coloured enough %d, of these on one of the six hues %.1f%%; the same after it %.1f%%' % (clear.sum(), 100 * (two | one)[clear].mean(), 100 * (lambda q: ((np.sort(q, 1)[:, 2] - np.sort(q, 1)[:, 1] < 3) | (np.sort(q, 1)[:, 1] - np.sort(q, 1)[:, 0] < 3))[np.ptp(q, 1) > 12].mean())(v[0][LAST + 1:])))
# The page's rule counts from six entries before the first ring; the rows of 1,376 begin with the first ring ("less the 6 before the first ring", analysis/breadth-page/walk/breadth_shape.py).
for less in (0, 6):
    e = entry(np.arange(len(s))) - less; g = e >= 0; H = np.full(214 * 1376, -1); H[e[g]] = hue[g]; G = np.full((214, 1376), -1); G[1:] = H[:213 * 1376].reshape(213, 1376)   # the first of the 214 rows lies before the list
    if not less:
        def alike(k): g = (H[:-k] >= 0) & (H[k:] >= 0); return (H[:-k] == H[k:])[g].mean()
        t = np.array([alike(k) for k in range(100, 4001)]); print('equal hues k places on, best distances:', *('%d: %.1f%%' % (100 + k, 100 * t[k]) for k in np.argsort(-t)[:4]), '| typical %.1f%%' % (100 * np.median(t)))
    col = np.arange(1376); col = ((np.floor((col + .5) * 1370 / 1376) + .5) * 1024 / 1370).astype(int); row = ((np.arange(214) + .5) * 128 / 214).astype(int)
    def same(X, twin): a, b = X[:-1][twin], X[1:][twin]; g = (a >= 0) & (b >= 0); return 100 * (a == b)[g].mean()
    rows = col[:-1] == col[1:]; lines = row[:-1] == row[1:]
    print('list counted from %d: neighbouring columns that should repeat agree in %.1f%%, others %.1f%% | rows that should repeat %.1f%%, others %.1f%%' % (less, same(G.T, rows), same(G.T, ~rows), same(G, lines), same(G, ~lines)))
P = np.full((128, 1024), -1); votes = np.zeros((128, 1024, 6), int); y, x = np.nonzero(G >= 0); np.add.at(votes, (row[y], col[x], G[y, x]), 1); read = votes.sum(2) > 0; P[read] = votes.argmax(2)[read]
print('second picture: %d x %d, pixels with a hue %.1f%%, share of the six hues red, cyan, green, magenta, blue, yellow:' % (P.shape[1], P.shape[0], 100 * read.mean()), *('%.0f%%' % (100 * q) for q in np.bincount(P[read], minlength=6) / read.sum()))
if len(sys.argv) > 2:
    from PIL import Image
    pal = np.array([(0, 0, 0), (255, 0, 0), (0, 255, 255), (0, 255, 0), (255, 0, 255), (0, 0, 255), (255, 255, 0)], np.uint8); Image.fromarray(pal[P + 1]).resize((1024, 256), 0).save(sys.argv[2])
far = v[0][:LAST + 1][r[:LAST + 1] > 95]; plane = np.min([abs(far[:, i] - far[:, j]) for i, j in ((0, 1), (0, 2), (1, 2))], 0)
print('frames farther than 95 levels from the middle: two of the three numbers differ by less than 4 in %.1f%%; at right angles, less than 4 levels from a plane %.1f%%' % (100 * (plane < 4).mean(), 100 * (plane / 2 ** .5 < 4).mean()))
