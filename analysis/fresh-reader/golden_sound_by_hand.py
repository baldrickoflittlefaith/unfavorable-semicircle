"""One sentence in the sound of GOLDEN, from the wave to the numbers, with only the
figures printed on the wiki page. Nothing but the known sentence is compared or printed.
python -B analysis/fresh-reader/golden_sound_by_hand.py"""
import glob, subprocess, sys
import numpy as np
from scipy.optimize import lsq_linear
SR = 44100
f = glob.glob('one-offs/second-channel/*GOLDEN*.webm')[0]
T0 = 17586.38                                    # from the page's link
SENT = 'This network connection does not exist.'
target = np.array([[ord(c), 0] for c in SENT]).ravel().astype(float)
raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(T0 - 5), '-i', f, '-t', '12',
                      '-vn', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32).astype(float)
print('mean %.3f lowest %.3f highest %.3f' % (x.mean(), x.min(), x.max()))
F = np.fft.rfft(x); F[np.fft.rfftfreq(len(x), 1 / SR) > 1500] = 0; x = np.fft.irfft(F, len(x))   # the whine
step = SR / 27.29225                             # joins a second
near = step * (1 - 1 / 3.193)                    # how far a piece goes back: "about two thirds"

def lay(phase, wide=600, trim=0):
    """moves every piece back; returns places of the pieces and the mean difference"""
    n = int((len(x) - phase) / step) - 1
    cut = [int(round(phase + k * step)) for k in range(n + 1)]
    L = int(step) - 2 * trim
    place, cost = [0], []
    for k in range(1, n):
        a, b = x[cut[k-1] + trim:][:L], x[cut[k] + trim:][:L]
        best = min((np.sqrt(np.mean((a[s:] - b[:L - s]) ** 2)), s)
                   for s in range(int(step / 3.193) - wide, min(int(step / 3.193) + wide, L - 300), 4))
        s = min((np.sqrt(np.mean((a[s:] - b[:L - s]) ** 2)), s)
                for s in range(best[1] - 4, best[1] + 5))
        cost.append(s[0]); place.append(place[-1] + s[1])
    return cut, place, cost

best = min((np.median(lay(p, 400, 40)[2]), p) for p in range(0, int(step), 100))
best = min((np.median(lay(p, 400, 40)[2]), p) for p in range(best[1] - 100, best[1] + 101, 20))
print('phase of the joins %d, median difference in the overlaps %.4f' % best[::-1])
phase = best[1]
HEAD, TAIL = (int(a) for a in (sys.argv[1:] or (145, 80)))   # samples left out at the ends of a piece
L = int(step) - HEAD - TAIL
n = int((len(x) - phase) / step) - 1
def cutting(phase):
    return [x[int(round(phase + k * step)) + HEAD:][:L] for k in range(n)]
def on_all(phase, rounds=5):
    """every piece is laid on the mean of all the others, first in order, then again"""
    W = cutting(phase); tot = np.zeros(n * 700 + 3 * L); cnt = tot.copy(); place = [None] * n; err = []
    for turn in range(rounds):
        err = []
        for k, w in enumerate(W):
            if turn: tot[place[k]:][:L] -= w; cnt[place[k]:][:L] -= 1
            if turn or k:
                near = place[k] if turn else place[k - 1] + 506
                def off(g):
                    c = cnt[g:g + L]; o = c > 0
                    return np.abs(tot[g:g + L][o] / c[o] - w[o]).mean() if o.sum() > 300 else 9
                e, g = min((off(g), g) for g in range(max(near - 172, 0), near + 173)); err.append(e)
            else: g = 200
            tot[g:g + L] += w; cnt[g:g + L] += 1; place[k] = g
    return tot, cnt, place, np.median(err) * 128
place = min((on_all(q, 1)[3], q) for q in range(phase - 40, phase + 41, 10)); phase = place[1]
tot, cnt, place, e = on_all(phase)
print('pieces begin at %d; difference in the overlaps %.2f of 255' % (phase, e))
y = (tot / np.maximum(cnt, 1))[place[0]:place[-1] + L]
place = np.array(place) - place[0]
print('mean step between pieces %.1f samples' % np.diff(place).mean())
print('laid back: %.2f s of %.2f s' % (len(y) / SR, len(x) / SR))
R = 171.47                                       # numbers a second
t = np.arange(0, len(y) / SR * R - 1, .5)       # two heights for every number: the price of zeros depends on it
h = np.interp(t / R * SR, np.arange(len(y)), y)
N = int(t[-1]) + 1

# From here on the page of 24 December did not suffice. Five settings were taken from the
# project's program analysis/golden-source/final.py; two heights a number,
# the highest tone, volume, clipping and the price of zeros. "page only" shows the result without them.
FIRST, COUNT = int(5 / 3.193 * R) - 90, 200
keep = (t > FIRST + 20) & (t < FIRST + COUNT - 20)
def read(shift, cut, volume, clip, zeros):
    """cut: highest tone of the curve as a share of half the rate; volume and 1.25: height of
    the wave to number; clip: heights below 0 only say "0 or less"; zeros: rule of most zeros"""
    v = ((h[keep] + 1) * 128 - (1.25 if volume != 1 else 0)) / volume
    u = t[keep][:, None] - np.arange(FIRST, FIRST + COUNT) - shift
    A = cut * np.sinc(cut * u) * np.where(abs(u) < 80, np.cos(np.pi * u / 160) ** 2, 0)
    A = np.c_[A, np.ones(len(v)), -np.ones(len(v))]         # a small free shift of the whole height
    use = np.ones(len(v), bool); w = np.r_[np.full(COUNT, .03), 1, 1]
    for k in range(8 if zeros else 3):
        q = lsq_linear(np.vstack([A[use], np.diag(w)]), np.r_[v[use], np.zeros(COUNT + 2)], (0, 255)).x
        m = A @ q
        if clip: use = ~((v < -.6) & (m < -.3))
        if zeros: w[:-2] = np.clip(2 / (q[:-2] + 30 * (1.5 / 30) ** (min(k, 6) / 6)), .01, 1.5)
    return q[:-2], np.sqrt(np.mean((m - v)[use] ** 2))
def compare(b):
    d = [np.sqrt(np.mean((b[k:k + 78] - target) ** 2)) for k in range(len(b) - 78)]
    return min(d), int(np.argmin(d))
rng = np.random.default_rng(1)
for name, s in (('page only', (1, 1, False, False)), ('without zeros', (.955, .966, True, False)),
                ('curve to half the rate', (1, .966, True, True)), ('without volume', (.955, 1, True, True)),
                ('without clipping', (.955, .966, False, True)), ('all four', (.955, .966, True, True))):
    # the start is the one with the smallest misfit; the sentence has no part in the choice
    miss, p = min((read(p, *s)[1], p) for p in np.arange(0, 1, .05))
    b, miss = read(p, *s)
    d, k = compare(b); w = b[k:k + 78]
    odd = [np.sqrt((((w[::2] - rng.permutation(target[::2])) ** 2).sum() + (w[1::2] ** 2).sum()) / 78) for _ in range(10000)]
    e = abs(np.round(w[::2]) - target[::2])
    print('%-23s start %.2f misfit %.2f | difference %.2f, best of 10,000 orders %.1f | letters exact %d, off by one %d, more %d | place in the video %.2f s'
          % (name, p, miss, d, min(odd), (e == 0).sum(), (e == 1).sum(), (e > 1).sum(),
             T0 - 5 + (phase + (FIRST + k + p) / R * SR * 3.193) / SR), flush=True)
