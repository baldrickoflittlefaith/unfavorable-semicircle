"""The shape of DUAL and one sentence of its sound with only the words of the page. FOLDER holds DUAL0.rgb to DUAL9.rgb, one colour a frame (the mean of all pixels),
ffmpeg -nostdin -i VIDEO -vf scale=1:1:flags=area -pix_fmt rgb24 -f rawvideo DUALn.rgb        and the sound of DUAL 5 at 1,000 values a second, two channels:
ffmpeg -nostdin -i "DUAL 5.webm" -ar 1000 -f f32le dual5.f32, and the same from "DUAL 5.mp4" as dual5mp4.f32                                 python -B dual_by_hand.py FOLDER"""
import itertools, sys
import numpy as np
D = sys.argv[1]; v = [np.fromfile('%s/DUAL%d.rgb' % (D, n), np.uint8).reshape(-1, 3).astype('f4') for n in range(10)]
print('frames', [len(a) for a in v]); f = np.concatenate(v); print('frames in all', len(f), '| both frames of a colour identical: %.1f%%' % (100 * (f[::2] == f[1::2]).all(1).mean()))
n9 = np.flatnonzero(abs(np.diff(v[9], axis=0)).max(1) > 1)[-1]; print('last change of colour in DUAL 9 at %d:%02d' % (n9 // 1800, n9 // 30 % 60), '| 769 x 769 =', 769 ** 2)
p = (f[::2] + f[1::2]) / 2; m = (np.diff(p, axis=0) ** 2).sum(1)
print('average squared step from one point to the next, after points 1, 2, 3 of a group: %.2f %.2f %.2f' % tuple(m[k::3].mean() for k in range(3)))
t = p[:591360].reshape(-1, 3, 3); print('triangles', len(t), '| size across, up, back', np.ptp(p, 0))
low, high = np.percentile(p, (.02, 99.98), 0); print('size without the outermost 0.02% on each side', high - low)
def shared(t, sine=0.):                                          # which side of one triangle is which side of the next, only where all colours agree exactly
    u, w = t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]; size = np.linalg.norm(u, axis=1) * np.linalg.norm(w, axis=1); area = (np.linalg.norm(np.cross(u, w), axis=1) > sine * size) & (size > 0)
    a, b = t[:-1], t[1:]; g = area[:-1] & area[1:]; out = {}
    if sine: g &= (a[:, 1] != b[:, 1]).any(1)
    for (i, j), (k, l) in itertools.product(((0, 1), (1, 2), (2, 0)), itertools.permutations(range(3), 2)):
        hit = g & (a[:, i] == b[:, k]).all(1) & (a[:, j] == b[:, l]).all(1); out['%d%d=%d%d' % (i + 1, j + 1, k + 1, l + 1)] = int(hit.sum())
        if (i, j, k, l) == (2, 0, 0, 2): place = [int(hit[::2].sum()), int(hit[1::2].sum())]
    w = sorted(((c, k) for k, c in out.items() if k != '31=13'), reverse=True)[:2]
    return 'pairs %d | last point = first and first = last: %d, from even and odd places %s | next ways %s' % (g.sum(), out['31=13'], place, w)
one = f[::2]; print('WebM, not on a line:', shared(one[:591360].reshape(-1, 3, 3)))
# The page does not say how near to a line is too near. analysis/dual-page/joins.py: the sine of the angle at the first corner must be over 0.3, and the middle corners must differ.
print('WebM, not near a line:', shared(one[:591360].reshape(-1, 3, 3), .3)); start = 60000 * np.arange(10)
for n in (5, 9):
    q = np.fromfile('%s/mp4-%d.rgb' % (D, n), np.uint8).reshape(-1, 3).astype('f4')[::2]; k = -start[n] % 3; q = q[:len(p) - start[n]]                # the first whole triangle of this video
    for late in (0, 1): r = q[k + late:]; print('MP4 of DUAL %d, groups begun %d later:' % (n, late), shared(r[:len(r) // 3 * 3].reshape(-1, 3, 3), .3))
# order by boxes: the middle of the cube is not on the page; it is found from the page's statement that the last 1% lie on the first cuts
last = p[-5461:]; mid = np.zeros(3)
for q in range(3): c = np.arange(*np.percentile(p[:, q], (10, 90)), .25); h = np.array([(abs(last[:, q] - z) < 1.5).mean() - (abs(p[:-5461, q] - z) < 1.5).mean() for z in c]); mid[q] = c[h.argmax()]
near = lambda x: 100 * (abs(x - mid) < 1.5).any(1).mean(); print('middle of the cube', mid, '| within 1.5 levels of a cut: last 5,461 points %.0f%%, others %.0f%%' % (near(last), near(p[:-5461])))
main = p; box = (main > mid) @ (4, 2, 1); place = [np.median(np.flatnonzero(box == b)) for b in range(8)]; rank = np.argsort(np.argsort(place)); print('boxes in the order sent (1 = high; red, green, blue):', *('%d%d%d' % (b >> 2, b >> 1 & 1, b & 1) for b in np.argsort(place)))
rng = np.random.default_rng(1); i, j = np.sort(rng.integers(0, len(p), (2, 200000)), 0)
for side in (230, 240, 250, 260):
    low = np.tile(mid - side / 2, (len(p), 1)); w = side; key = np.zeros(len(p), int)
    for _ in range(6): w /= 2; b = p > low + w; low = low + b * w; key = key * 8 + rank[b @ (4, 2, 1)]
    print('cube %d levels wide, six halvings: %.1f%% of random pairs in the wrong order' % (side, 100 * (key[i] > key[j]).mean()))
# the sentence: one near-silent part of DUAL 5, in both copies. The page does not say which copy it used
def flat(s, a, b):
    x = np.convolve(s[int(a * 1000):int(b * 1000)], np.ones(50) / 50, 'same'); q = np.lib.stride_tricks.sliding_window_view(x, 600); calm = np.ptp(q, 1) < .004; on = np.zeros(len(x), bool)
    for k in np.flatnonzero(calm): on[k:k + 600] = True
    e = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0])); out = []
    for u, w in zip(e[::2], e[1::2]):
        cut = u
        for k in range(u + 1, w + 1):
            if k == w or abs(x[k] - np.median(x[cut:k])) > .004:
                if k - cut >= 600: out.append((a + cut / 1000, (k - cut) / 1000, float(np.median(x[cut:k]))))
                cut = k
    return out
for copy, name in (('WebM', 'dual5.f32'), ('MP4', 'dual5mp4.f32')):
    s = np.fromfile(D + '/' + name, '<f4').reshape(-1, 2); print('%s COPY. sound: %d:%04.1f, greatest difference of the two channels %.4f' % (copy, len(s) // 60000, len(s) / 1000 % 60, abs(s[:, 0] - s[:, 1]).max())); s = s[:, 0]
    h = flat(s, 298, 331); print('level stretches from 4:58:', len(h), '| each lasts %.1f to %.1f s' % (min(q[1] for q in h), max(q[1] for q in h))); y = np.array([q[2] for q in h]); print('heights', y.round(4))
    u = np.arange(.0015, .02, .000002); miss = np.array([abs(y / z - np.round(y / z)).mean() for z in u]); b = u[miss.argmin()]; far = abs(u / b - 1) > .03
    print('step for which all are whole numbers: %.5f of full height (1/%.0f), average miss %.3f, greatest %.3f | best step elsewhere misses by %.3f' % (b, 1 / b, miss.min(), abs(y / b - np.round(y / b)).max(), miss[far].min()))
    n = np.round(y / b).astype(int); print('numbers', *(128 + n)); print('read with silence at 128: %s | at 127: %s | at 129: %s' % tuple(''.join(chr(z + k) for k in n) for z in (128, 127, 129)))
    every = [q for q in flat(s, 0, 3960)]; z = np.array([q[2] for q in every]) / b; w = abs(z) > 5; print('whole sound: %d level stretches away from silence, average miss %.3f' % (w.sum(), abs(z - np.round(z))[w].mean()))
    print(''.join((' ' if k and every[k][0] - every[k - 1][0] > 4 else '') + chr(128 + int(round(z[k]))) for k in range(len(z)) if w[k]))
