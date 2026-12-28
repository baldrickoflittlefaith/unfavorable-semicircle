"""The CRC-32 example of LOCUS 6 with only the words of the page.  ten.s16 holds ten minutes of the sound from 7,350 s:
ffmpeg -nostdin -ss 7350 -t 600 -i "LOCUS 6.webm" -f s16le ten.s16        python -B locus_sound_by_hand.py ten.s16"""
import sys
import numpy as np
START, RATE = 7350.0, 44100
s = np.fromfile(sys.argv[1], '<i2').astype(float)
t = []
for n in range(256):
    for _ in range(8): n = (n >> 1) ^ (0xEDB88320 if n & 1 else 0)
    t.append(n)
table = np.array(t, '<u4').view(np.uint8).astype(int)            # 1,024 bytes, the lowest byte of each number first
def alaw(b):                                                     # the telephone format's published rule: byte to height
    b = b ^ 0x55; e = (b >> 4) & 7; m = b & 15
    h = np.where(e == 0, m * 16 + 8, (m * 16 + 264) << np.maximum(e - 1, 0))
    return np.where(b & 128, h, -h).astype(float)
second = alaw((table - 128) & 255)                               # the second byte of (b - 128) x 256
def at(first, count):                                            # the sound at one height in two, `first` in seconds
    p = (first - START + np.arange(count) / 180.0) * RATE; i = p.astype(int); f = p - i
    return s[i] * (1 - f) + s[i + 1] * f
like = lambda a, b: float(np.corrcoef(a, b)[0, 1])
def seek(part):
    n = len(part); q = (part - part.mean()) / part.std(); steps = np.arange(START, START + 590, 1 / 1440); r = np.empty(len(steps))
    for i, x in enumerate(steps):
        h = at(x, n); r[i] = ((h - h.mean()) @ q) / n / (h.std() + 1e-9)
    return steps, r
print('table begins', table[:12], '| bytes 773 to 778', table[773:779])
x, r = seek(second[:192]); i = r.argmax(); first = x[i]; far = abs(x - first) > .02
print('first 192 bytes: at %.3f s, likeness %.3f, elsewhere at most %.3f, lowest %.3f' % (first, r[i], r[far].max(), r.min()))
want = first + 192 / 180; x, r = seek(second[192:]); i = r.argmax(); far = abs(x - x[i]) > .02
print('other 832 bytes: expected at %.3f s, best at %.3f s, likeness %.3f, elsewhere at most %.3f' % (want, x[i], r[i], r[far].max()))
rng = np.random.default_rng(1); h = at(x[i], 832); w = table.reshape(256, 4)
print('20 tables with their numbers shuffled: at most %.3f' % max(like(h, alaw((w[rng.permutation(256)].ravel()[192:] - 128) & 255)) for _ in range(20)))
# Step 3. The page named the rule but did not give it; the five weights, the generator and the place in the WAV file are from analysis/locus-page/v4/table.py
PLACE = 10810344                                                 # value of the WAV file at which the table begins; two random numbers are drawn for each value
def draws(seed, skip, n):
    a, c, A, C, k = 214013, 2531011, 1, 0, skip                  # jump over `skip` draws, then list n
    while k:
        if k & 1: A, C = A * a % 2 ** 32, (C * a + c) % 2 ** 32
        a, c, k = a * a % 2 ** 32, (c * a + c) % 2 ** 32, k // 2
    s = (seed * A + C) % 2 ** 32; out = []
    for _ in range(n): s = (s * 214013 + 2531011) % 2 ** 32; out.append((s >> 16 & 32767) / 32767 - .5)
    return np.array(out)
fine = first + np.arange(-40, 41) / 40000; first = fine[np.argmax([like(at(z, 1024), second) for z in fine])]
print('beginning, more exactly: %.5f s, likeness of the 1,024 heights %.4f' % (first, like(at(first, 1024), second)))
# The sound ends at 171 Hz and 360 heights a second need 180, so each height runs into its neighbours. How far is measured on the known byte heights, and undone.
K = 40
def spread(y):                                                   # y = sum of w[k] x (byte height k places on)
    M = np.column_stack([second[K + k:1024 - K + k] for k in range(-K, K + 1)]); return np.linalg.lstsq(np.column_stack([M, np.ones(len(M))]), y[K:1024 - K], rcond=None)[0][:-1]
y2, y1 = at(first, 1024), at(first - 1 / 360, 1024); w2, w1 = spread(y2), spread(y1)
def matrix(w, shift=0):
    A = np.zeros((1024, 1024)); i = np.arange(1024)
    for k in range(-K, K + 1):
        j = i + k + shift; g = (j >= 0) & (j < 1024); A[i[g], j[g]] = w[k + K]
    return A
A = np.vstack([matrix(w2), matrix(w1, 1)]); left = np.concatenate([y1 - matrix(w1) @ second, y2 - matrix(w2) @ second])  # what the byte heights leave unexplained
heard = np.linalg.solve(A.T @ A + np.eye(1024) * 1e-3 * np.trace(A.T @ A) / 1024, A.T @ left)
W = [np.float32(w) for w in (2.033, -2.165, 1.959, -1.590, .6149)]                                                    # calculated in single precision, as Audacity does
def dither(seed, late=0, many=20000, start=0):
    g = np.random.default_rng(start); r = draws(seed, 2 * PLACE + late, 2048).reshape(-1, 2).sum(1).astype('f4'); e = list(g.uniform(-1.5, 1.5, (5, many)).astype('f4')); miss = np.zeros(many); said = np.empty(1024)
    for j in range(0, 1024, 64):
        n = np.empty((64, many))
        for i in range(64):
            v = np.float32((table[j + i] - 128) * 256); x = np.full(many, v)
            for w, z in zip(W, e): x = x + w * z
            o = np.rint(x + r[j + i]); e = [x - o] + e[:4]; n[i] = o - v
        h = alaw(n.astype(int) & 255); said[j:j + 64] = h[:, miss.argmin()]                       # predicted before it is compared
        miss = miss / 2 + np.minimum((h - heard[j:j + 64, None]) ** 2, 756 ** 2).sum(0); k = np.repeat(np.argsort(miss)[:200], many // 200)
        miss = miss[k]; e = [z[k] + (g.normal(0, .02, many) * (np.arange(many) % (many // 200) > 0)).astype('f4') for z in e]
    return like(said[128:], heard[128:])
print('dither of 896 bytes, each predicted before it is used. Number 1479098033, five sets of random memories:', *('%.3f' % dither(1479098033, start=k) for k in range(5)))
print('random numbers one late: %.3f | 20 other starting numbers: at most %.3f' % (dither(1479098033, 1), max(dither(int(z)) for z in rng.integers(1, 2 ** 31, 20))))
