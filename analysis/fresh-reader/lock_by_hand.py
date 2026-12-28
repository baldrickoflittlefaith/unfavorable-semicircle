"""LOCK: the picture, one passage of each program, the icon and the cube, with only the words of the two pages.
FOLDER holds lock.rgb (one colour a frame, made as in fend_by_hand.py) and lock.f32 (ffmpeg -nostdin -i LOCK.mkv -map 0:a -f f32le). The two programs are only read.
python -B lock_by_hand.py FOLDER HEARTHSTONE.EXE DOOM3.EXE"""
import sys
import numpy as np
from PIL import Image
from scipy.fft import rfft, irfft
D = sys.argv[1] + '/'; h, d = (np.fromfile(p, np.uint8) for p in sys.argv[2:4]); like = lambda a, b: float(np.corrcoef(np.ravel(a), np.ravel(b))[0, 1])
print('== PICTURE'); f = np.fromfile(D + 'lock.rgb', np.uint8).reshape(-1, 3).astype(float); g = f.mean(1); far = lambda q, k: like(q[k:], q[:-k])
r = {k: far(g, k) for k in range(60, 400)}; print('frames', len(f), '| likeness by distance', {k: round(r[k], 2) for k in (150, 190, 196, 197, 198, 205, 250)}, '| best', max(r, key=r.get), '| middle %.2f' % np.median(list(r.values())))
for s in (3, 4, 5): rng = np.random.default_rng(s); print('  20 random orders, best at any distance %.3f' % max(max(far(q, k) for k in range(60, 400)) for q in (rng.permutation(g) for _ in range(20))))
for n in (5, 10, 20, 30):
    a, b = (max(range(int(lo * n), int(hi * n) + 1), key=lambda k: far(g, k)) for lo, hi in ((195, 199), (190, 206))); print('  %d rows: best of 195 to 199 a row %d (%.3f), of 190 to 206 a row %d (%.3f)' % (n, a, far(g, a), b, far(g, b)))
k = (19 * np.arange(len(f)) / 15 + .35).astype(int); print('  frame 25001', f[25001].astype(int), 'is pixel', k[25001], '| pixels never shown', 62500 - len(set(k)))
S = np.memmap(D + 'lock.f32', '<f4', 'r').reshape(-1, 2); s = np.asarray(S[:, 0], float); less = lambda v: v - np.convolve(v, np.ones(9) / 9, 'same')
def seek(q, B):
    B = B - B.mean(); m = len(q); q = q - q.mean(); q = q / np.sqrt((q ** 2).sum()); N = 2 ** 24; c = irfft(rfft(B, N) * np.conj(rfft(q, N)), N)[:len(B) - m + 1]; a, e = np.r_[0, np.cumsum(B)], np.r_[0, np.cumsum(B * B)]
    va = e[m:] - e[:-m] - (a[m:] - a[:-m]) ** 2 / m; c = np.where(va > m, c / np.sqrt(np.maximum(va, 1)), 0); k = int(c.argmax()); w = c.copy(); w[max(0, k - 2000):k + 2000] = 0; return 'byte %d, likeness %.2f, elsewhere %.2f' % (k, c[k], w.max())
print('== HEARTHSTONE, 929 to 933 s'); H = h.astype(float)
for name, st in (('from 929 s exactly', 929 * 48000), ('from the edge of a byte: a whole number of 32 samples after 58,480', 929 * 48000 + 16)):
    q = s[st:st + 192000].reshape(-1, 32).mean(1); print(' ', name, '\n    as it is, reversed:', seek(q[::-1], H), '\n    slow change removed, reversed:', seek(less(q)[::-1], less(H)), '\n    slow change removed, forwards:', seek(less(q), less(H)))
n = 262144; q = s[58480:58480 + n * 32].reshape(256, 256, 4, 32).mean(3); ic = (q[..., 1:] - q[..., :1])[:, ::-1]; t = h[11234624 - n:11234624].reshape(256, 256, 4)[::-1, :, 2::-1]
print('  icon, rows 70 to 144, red green blue and together:', [round(like(ic[70:145, :, i], t[70:145, :, i]), 2) for i in range(3)], round(like(ic[70:145], t[70:145]), 2))
for o in (0, 16, 32, 64, 96):
    pk = s[35 * 48000 + o:][:60 * 48000].reshape(-1, 128).max(1); r = {k: far(pk, k) for k in range(100, 400)}; k = max(r, key=r.get); print('  highest of every 128 samples from 0:35 and %d samples: row %d at %.2f, more than ten away %.2f' % (o, k, r[k], max(v for j, v in r.items() if abs(j - k) > 10)))
print('== DOOM 3'); E = d.astype(float); print('  zeros at the end', len(d) - 1 - np.flatnonzero(d)[-1])
def values(at, step, count): b = int(at); c = np.r_[0, np.cumsum(s[b:b + int(count * step) + 3])]; return np.diff(np.interp(at - b + np.arange(count + 1) * step, np.arange(len(c)), c)) / step
for T in (1290, 1610):
    for step in (32.698, 32.697826): q = values(T * 48000., step, 5872); print('  %d s, %s samples a byte: calculated byte %d | found' % (T, step, round(len(d) - (T - 2.64) * 48000 / step - 5872)), seek(less(q)[::-1], less(E)))
R = 190; row = np.array([values(374.6 * 48000 + j * 18703, 18703 / 572, 572) for j in range(R)]); z = row[:, :570].reshape(R, 190, 3).mean(2)[:, ::-1]; lo, hi = np.percentile(z, [2, 98])
Image.fromarray(((z - lo) / (hi - lo) * 255).clip(0, 255).astype(np.uint8)).resize((760, 760), 0).save(D + 'cube.png'); print('  cube, likeness of neighbouring rows %.2f' % like(row[1:], row[:-1]))
print('== RIGHT CHANNEL'); y = np.asarray(S[:, 1], float); a = 12 * 48000; c = {k: like(y[a:a + 11815], y[a + k:a + k + 11815]) for k in range(9000, 14000)}; k = max(c, key=c.get); print('  repeats after %d samples at %.3f' % (k, c[k]))
e = abs(y[:len(y) // 480 * 480]).reshape(-1, 480).max(1); e = np.flatnonzero(e > .01); print('  heard from %.2f to %.2f s of %.2f' % (e[0] / 100, e[-1] / 100, len(y) / 48000))
b = np.array([y[int(34 * 48000 + i * 11815.4):][:11815] for i in range(6540)], dtype=np.float32); w = [like(b[i], b[i - 1]) for i in range(1, 6540)]
print('  blocks from 0:34 whose likeness to the one before is under 0.5, 0.7, 0.9:', [int((np.nan_to_num(w) < m).sum()) for m in (.5, .7, .9)], '(the page gives 147 and no mark)')
# NOT ON THE PAGE, from analysis/lock-right/screen.py: 160 values a block, first block edge at 15 values, slow wave taken off, average of three, under 0.7 or sound beginning or ending
P = 11815.4 / 160; e = np.arange(15 * P, len(y), P); c = np.r_[0, np.cumsum(y)]; v = np.diff(np.interp(e, np.arange(len(c)), c)) / P; v[1:] -= .9535 * v[:-1]; v = np.convolve(v, np.ones(3) / 3, 'same'); b = v[:len(v) // 160 * 160].reshape(-1, 160)
E2 = np.sqrt((b * b).sum(1)); q = E2 < .02; out = np.array([0] + [0 if q[i] and q[i - 1] else 1 if q[i] != q[i - 1] else int((b[i] * b[i - 1]).sum() / (E2[i] * E2[i - 1]) < .7) for i in range(1, len(b))])[140:]
print('  the same with the project\'s settings: blocks', len(out), '| unlike the one before', out.sum(), '| neighbours joined', int(((out == 1) & (np.r_[0, out[:-1]] == 0)).sum()), '| silent blocks', int(q[140:].sum()))
