"""LOCUS's soundtracks turned back into bytes with the words of its page alone (version of 25 December 2026, before its
fourth rewriting).  Marked 'mine': not on the page.
Input, mine: each sound once at 1,440 samples a second, four to a height (the page: 360 heights a second):
  ffmpeg -nostdin -i "LOCUS 2.webm" -vn -ar 1440 -f f32le DIR/s2.f32
Run:  python -B locus_files_by_hand.py DIR sentence|icon|cuts [OUT.png]"""
import os, sys
import numpy as np
from scipy.signal import firwin, resample_poly
DIR, WHAT = sys.argv[1:3]
def alaw(b):                                         # published rule of the telephone format, in units of 1/128 of full height
    b = np.asarray(b) ^ 0x55; e = (b >> 4) & 7; m = b & 15
    return np.where(b & 128, 1, -1) * np.where(e == 0, m * 16 + 8, (m * 16 + 264) << np.maximum(e - 1, 0)) / 256.
like = lambda a, b: float(np.corrcoef(a, b)[0, 1])
def load(n):
    x = np.fromfile(os.path.join(DIR, 's%d.f32' % n), '<f4') * 128
    return x
def heights(x, first, count, phase):                 # mine: 8 readings between two samples; phase in 32nds of a height
    a = max(0, first * 4 - 64); y = resample_poly(x[a:(first + count) * 4 + 64], 8, 1, window=('kaiser', 8.))
    i = (np.arange(first, first + count) * 4 - a) * 8 + phase
    return y[np.clip(i, 0, len(y) - 1)]
# The page says that the slowing removed the highest pitches, but not how to put them back. Mine: what is lost changes its sign
# from height to height and otherwise changes slowly.  First heights of a pair are near 8 known ones (dither -2 to 5), so the
# loss is followed through them (best path), smoothed, and taken off both heights with opposite signs.
LOW = alaw(np.array([254, 255, 0, 1, 2, 3, 4, 5]))
def restore(h1, h2):                                 # many pieces side by side: arrays (pieces, pairs)
    h1, h2 = np.atleast_2d(h1), np.atleast_2d(h2); levels = np.arange(-60, 61.); R = 6; P, L = h1.shape; n = len(levels)
    pen = (np.arange(-R, R + 1) ** 2 / 8.).astype('f4'); back = np.zeros((L, P, n), 'i1')
    def cost(i):
        d = h1[:, i, None] - levels[None]; c = np.full(d.shape, 30., 'f4')
        for v in LOW: np.minimum(c, (d - v) ** 2, out=c)
        return c
    best = cost(0)
    for i in range(1, L):
        q = np.pad(best, ((0, 0), (R, R)), constant_values=1e9); low = np.full(best.shape, 1e9, 'f4')
        for k in range(-R, R + 1):
            v = q[:, R + k:R + k + n] + pen[k + R]; b = v < low; low[b] = v[b]; back[i][b] = k
        best = low + cost(i)
    path = np.empty((P, L), int); path[:, -1] = best.argmin(1); r = np.arange(P)
    for i in range(L - 1, 0, -1): path[:, i - 1] = path[:, i] + back[i, r, path[:, i]]
    d = levels[path]; near = h1 - LOW[np.abs((h1 - d)[..., None] - LOW).argmin(-1)]        # the loss at each first height
    near = np.where(np.abs(near - d) < 5, near, d); K = 20    # the page: nothing above 171 of 180 Hz, so the loss has at most 9 cycles a second
    k = firwin(2 * K + 1, .062, window='hamming', fs=1.); s = np.stack([np.convolve(np.pad(v, K, 'edge'), k, 'valid') for v in near])
    full = np.stack([resample_poly(np.pad(v, 32, 'edge'), 2, 1)[65:-63] for v in s])     # the loss half a pair later, at the second height
    return h1 - s, h2 + full[:, ::2], float(best.min(1).mean() / L)
def whole(x, ph, L=2000, over=60):                   # a whole soundtrack: both heights of every pair
    total = len(x) // 8 - 8; O1, O2 = np.zeros(total, 'f4'), np.zeros(total, 'f4')
    for f in range(0, total, L * 200):
        n = min(L * 200 + 2 * over, total - f + over); h = heights(np.pad(x, (over * 8, over * 8 + 64)), f * 2, (L * 200 + 2 * over) * 2, ph)
        a = np.stack([h[j * L * 2:j * L * 2 + (L + 2 * over) * 2] for j in range(200)]); u, v, _ = restore(a[:, 0::2], a[:, 1::2])
        m = min(L * 200, total - f); O1[f:f + m] = u[:, over:-over].ravel()[:m]; O2[f:f + m] = v[:, over:-over].ravel()[:m]
    return O1, O2
TABLE = alaw(np.arange(256) ^ 128)                   # height of the second byte for each byte of the file
# A negative first byte borrows 1 from the second.  The page gives an example of a negative number, but does not say that the
# second byte is then one too low; found here because the heads of the icons did not fit without it.
def expect(b, neg): return np.where(neg, TABLE[np.maximum(np.asarray(b, int) - 1, 0)], TABLE[b])
def tobytes(h2, h1): return np.minimum(np.abs(np.asarray(h2)[:, None] - TABLE[None]).argmin(1) + (np.asarray(h1) > -9), 255)
SAID = 'This program cannot be run in DOS mode.'
if WHAT in ('sentence', 'icon'):
    x = load(2); CODE = np.frombuffer(SAID.encode(), 'u1')
    res = []
    for ph in range(0, 64):                          # mine: every phase, with either height of a pair first
        h = heights(x, 0, 3000, ph); a, b, c = restore(h[0::2], h[1::2]); a, b = a[0], b[0]; e = [np.abs(b[i:i + 39] - expect(CODE, a[i:i + 39] > -9)).mean() for i in range(1400)]
        i = int(np.argmin(e)); res.append((e[i], ph, i, c, sorted(e)[1]))
    r = min(res); print('sentence: miss %.2f units at pair %d, phase %d/32, %.3f s; next best place %.1f' % (r[0], r[2], r[1], (r[2] * 2 + 1 + r[1] / 32) / 360, min(q[4] for q in res if q[1] == r[1])))
    ph = r[1]; h = heights(x, 0, 3000, ph); a, b, c = restore(h[0::2], h[1::2]); a, b = a[0], b[0]; got = tobytes(b[r[2]:r[2] + 39], a[r[2]:r[2] + 39])
    print('without knowing it: ', ''.join(chr(v) if 32 <= v < 127 else '.' for v in got), '| right %d of 39' % sum(got == np.frombuffer(SAID.encode(), 'u1')))
    for ch in range(0, 39, 6): print(repr(SAID[ch]), ord(SAID[ch]), 'first height %.1f, second expected %.1f' % (a[r[2] + ch], expect(CODE, a[r[2]:r[2] + 39] > -9)[ch]), 'heard %.1f' % b[r[2] + ch])
    start = r[2]
if WHAT == 'icon':
    # mine: a picture without compression begins with a published head of 40 bytes: 40, width, twice the height, 1 plane, bits
    import struct
    def head(w, bits): return np.frombuffer(struct.pack('<IiiHHI', 40, w, 2 * w, 1, bits, 0), 'u1')
    x = load(2); A, B = whole(x, ph); np.save(os.path.join(DIR, 'h2.npy'), B); np.save(os.path.join(DIR, 'h1.npy'), A); print('bytes of LOCUS 2:', len(B))
    for w, bits in ((48, 24), (48, 32), (32, 24), (48, 8)):
        q = head(w, bits); e = np.zeros(len(B) - len(q), 'f4')
        z = head(w, bits) == 0; m = np.zeros(len(B) - len(q), 'f4')
        for i, v in enumerate(q):                    # the bytes that are not 0: the worst; the 0s: the average, each miss at most 20
            s = slice(i, len(B) - len(q) + i); d = np.abs(B[s] - np.where(A[s] > -9, TABLE[max(int(v) - 1, 0)], TABLE[v]))
            if z[i]: m += np.minimum(d, 20) / z.sum()
            else: np.maximum(e, d, out=e)
        e = np.maximum(e, m); p = np.flatnonzero(e < 5.); print('%d x %d, %d bits: %d heads, at' % (w, w, bits, len(p)), p[:20].tolist(), 'steps', np.diff(p)[:16].tolist(), '| best others %s' % np.sort(e)[len(p):len(p) + 2].round(2))
        if (w, bits) == (48, 24): places = p
    pics = [tobytes(B[p + 40:p + 40 + 48 * 144], A[p + 40:p + 40 + 48 * 144]).reshape(48, 48, 3)[::-1, :, ::-1] for p in places]
    from PIL import Image
    avg = np.median(pics[:17], 0) if len(pics) >= 17 else np.median(pics, 0)
    im = np.hstack([pics[0], avg] + pics[-2:]).astype('u1'); Image.fromarray(im).resize((im.shape[1] * 6, 288), 0).save(sys.argv[3])
    print('likeness of the pictures with the first:', [round(like(pics[0].ravel(), q.ravel()), 2) for q in pics])
if WHAT == 'cuts':
    SEED, BLOCK = 1479098033, 220500
    W = [np.float32(w) for w in (2.033, -2.165, 1.959, -1.590, .6149)]
    def draws(skip, n):                              # random numbers from place `skip` on
        a, c, A, C, k = 214013, 2531011, 1, 0, skip
        while k:
            if k & 1: A, C = A * a % 2 ** 32, (C * a + c) % 2 ** 32
            a, c, k = a * a % 2 ** 32, (c * a + c) % 2 ** 32, k // 2
        s = (SEED * A + C) % 2 ** 32; out = []
        for _ in range(n): s = (s * a0 + c0) % 2 ** 32; out.append((s >> 16 & 32767) / 32767 - .5)
        return np.array(out)
    a0, c0 = 214013, 2531011
    # The five errors are 0 at the start of a block and the values of the file are whole numbers, so the noise of its first
    # values follows from the starting number alone, without the file.
    def noise(block, n=150):
        r = draws(2 * block * BLOCK, 2 * n).reshape(-1, 2).sum(1); e = [0.] * 5; out = []
        for i in range(n):
            s = sum(float(w) * z for w, z in zip(W, e)); o = np.rint(s + r[i]); e = [s - o] + e[:4]; out.append(int(o))
        return np.array(out)
    N = {b: noise(b) for b in range(0, 415)}
    for t in [int(v) for v in sys.argv[3].split(',')]:
        x = load(t); found = []                      # the phase: the choice whose first heights fit the 8 known ones best, at three places
        for ph in range(0, 64, 2):
            h = np.stack([heights(x, z, 1200, ph) for z in (1000000, 4000000, 8000000)]); found.append((restore(h[:, 0::2], h[:, 1::2])[2], ph))
        ph = min(found)[1]; total = len(x) // 8 - 8
        A = whole(x, ph)[0].astype(float); hits = []; Z = 2 ** 23
        for b, v in N.items():
            q = alaw(v & 255); q = q - q.mean(); m = len(q); F = FT if hits else np.fft.rfft(A, Z); FT = F; c = np.fft.irfft(F * np.conj(np.fft.rfft(q, Z)), Z)[:len(A) - m + 1]; s, s2 = (np.convolve(A ** k, np.ones(m), 'valid') for k in (1, 2)) if not hits else (s, s2)
            r = c / np.sqrt(np.maximum(s2 - s * s / m, 1e-6) * (q @ q)); i = int(r.argmax()); hits.append((r[i], b, i))
        first = np.array([b * BLOCK - i for r, b, i in hits]); v, c = np.unique(first, return_counts=True); v = v[c.argmax()]     # the start that most blocks give
        good = [(b, r) for (r, b, i), f in zip(hits, first) if f == v]; bad = [r for (r, b, i), f in zip(hits, first) if f != v]
        inside = [b for b in N if 0 <= b * BLOCK - v < total - 150]
        print('LOCUS %d: phase %d/32, %d bytes. %d blocks begin inside it, %d to %d; %d of them are found, all at one start, likeness %.2f to %.2f. The other %d blocks: at most %.2f, no two at one start: %s' % (
            t, ph, total, len(inside), inside[0], inside[-1], len(good), min(r for b, r in good), max(r for b, r in good), len(bad), max(bad), np.sort(c)[-2] < 2))
        print('   byte 0 of this reading is value %d of the WAV file, %.4f s into the sound; the sound ends about value %d' % (v, (1 + ph / 32) / 360, v + len(x) / 8))
