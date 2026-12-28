"""Reads one round of the right channel and lines of the left channel of CLEAN 0
with the steps printed on the wiki page, not with the project's programs.
Usage, from the project folder: python -B analysis/fresh-reader/clean_by_hand.py"""
import glob, subprocess
import numpy as np
SR = 44100
f = glob.glob('archive-org/unfavorablesemicircle_201912/youtube2/*CLEAN 0-*.webm')[0]
raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-vn',
    '-f', 'f32le', '-'], capture_output=True, check=True).stdout
both = np.frombuffer(raw, np.float32).reshape(-1, 2)
left, right = both[:, 0], both[:, 1]
np.set_printoptions(precision=1, suppress=True, linewidth=150)
print('samples', len(both), 'seconds', len(both) / SR)

def sharp(w, top):
    """removes everything above `top` Hz at once, with a Fourier transform"""
    F = np.fft.rfft(w)
    F[np.fft.rfftfreq(len(w), 1 / SR) > top] = 0
    return np.fft.irfft(F, len(w))

# right channel
low = sharp(right[:8 * SR], 150)
h = low[129:7 * SR:147]                                      # step 2
place = np.arange(21)
def show(v):
    return repr(''.join(chr(int(round(q))) for q in v))
for first in (0, 105, 209):                                     # the page does not say which 90 rounds
    part = h[first:first + 90 * 21]
    v = 128 + 128 * np.median(part.reshape(-1, 21), axis=0)  # step 3
    # the two runs of three equal marks: the two lowest stretches, 7 places apart
    k = min(range(21), key=lambda k: np.roll(v, -k)[[0, 1, 2, 7, 8, 9]].sum())
    v = np.roll(v, -k)
    print('90 rounds from height', first, ' before step 4:', show(v)); print(v)
    # step 4: the tone of 10 turns in 21 characters. (one) only its size changes;
    # (two) size and phase are both free
    level = lambda q: np.r_[q[0:3] - q[0:3].mean(), q[7:10] - q[7:10].mean()]
    F = np.fft.rfft(v); only = np.zeros_like(F); only[10] = F[10]
    tone = np.fft.irfft(only, 21)
    g = -(level(tone) @ level(v)) / (level(tone) @ level(tone))
    c, s = np.cos(2 * np.pi * 10 * place / 21), np.sin(2 * np.pi * 10 * place / 21)
    ab, *_ = np.linalg.lstsq(np.array([level(c), level(s)]).T, -level(v), rcond=None)
    for name, w in (('one', v + g * tone), ('two', v + ab[0] * c + ab[1] * s)):
        print(' step 4 (%s): added %.2f, size there before %.2f, runs level to %.2f' % (
            name, np.hypot(*np.linalg.lstsq(np.array([c, s]).T, w - v, rcond=None)[0]),
            2 * abs(F[10]) / 21, np.linalg.norm(level(w))), show(w)); print(w)
# which of the 147 starts is best by itself
part = low[int(.8 * SR) // 147 * 147:][:90 * 21 * 147].reshape(90, 21, 147)
spread = np.median(part, axis=0).std(axis=0)
print('start with the greatest spread of heights:', int(spread.argmax()))

# where the text begins and ends in this copy: envelope of the grid, by characters
g = 128 + 128 * sharp(right, 150)[129::147]
print('right channel, characters 190 to 230:', g[190:230])
for a, b in ((299250, 299420),): print('characters', a, 'on:', g[a:b])

# left channel: "100 bytes a second in the last stretch: one height for every 441 samples"
t0 = int(725 * SR)
last = sharp(left[t0:], 50)
cp = [bytes([n]).decode('cp437') for n in range(256)]        # the order of MS-DOS
def windows(n):
    try: return cp[n].encode('cp1252')[0]
    except UnicodeEncodeError: return None
# the start of the steps is not on the page. It is taken here as the one at which the
# two line-end bytes come nearest to 13 and 10 over 60 lines in the first round
best = []
for k in range(0, 1323, 3):
    v = 128 + 128 * last[3 * SR + k:][:441 * 180:441].reshape(60, 3)
    best.append((np.sqrt(((v[:, 1:] - [13, 10]) ** 2).mean()), k))
miss, k = min(best)
print('left: start %d of 1323, line ends miss 13 and 10 by %.2f; starts 100 samples off by %.2f and %.2f' % (
    k, miss, best[(k // 3 - 33) % 441][0], best[(k // 3 + 33) % 441][0]))
k %= 441
v = 128 + 128 * last[k::441]
print('first 45 steps from %.2f s:' % ((t0 + k) / SR)); print(v[:45])
# line 1 is the first step after the silence, where the channel rests at 128. (Looking for
# A to Z by height alone was tried first and came out two lines wrong: the blur lowers them)
one_step = int(np.argmax(np.abs(v[:200] - 128) > 20))
one = t0 + k + one_step * 441
place_of = {n: 3 * (n - 1) for n in range(1, 32)}                    # lines 1 to 31, from the start of the list
place_of |= {n: 115 + 3 * (n - 40) for n in range(40, 255)}          # lines 40 to 254
print('line 1 at step', one_step, 'sample', one, 'time %.3f s' % (one / SR))
print('steps read one by one, first round (character, line end, line end):')
for n in [65, 66, 67, 88, 89, 90, 130, 131, 132, 133]:
    q = one_step + place_of[n]
    print('  line', n, cp[n], v[q:q + 3], 'Windows number', windows(n))
# Two steps that the page lacked (found in the project's program, written anew here):
# the line ends are held at 13 and 10, so that only the characters are unknown, and the
# samples at which the wave is cut off at the lowest height are left out. One round of
# the list is 767 bytes, and the rounds after the first follow each other without a gap.
N = 767; L = N * 441
second = one + 701 * 441                                             # page: the first round stops after 701 bytes
def solve(first, top, cut=True):
    """first: sample of line 1. Returns the 767 values and the miss of the wave, in units of a byte"""
    t = np.arange(0, L, 49)                                          # nine samples to a step
    y = 128 + 128 * left[first + t].astype(float)
    H = np.arange(1, int(top * N / 100) + 1)
    turn = np.exp(2j * np.pi * np.outer(t / 441, H) / N)
    M = np.empty((len(t), N))
    for q in range(N):
        M[:, q] = (1 + 2 * (turn @ np.exp(-2j * np.pi * H * q / N)).real) / N
    fixed = {}
    for q in place_of.values(): fixed[(q + 1) % N] = 13; fixed[(q + 2) % N] = 10
    free = [q for q in range(N) if q not in fixed]
    A = np.c_[M[:, free], np.ones(len(t))]                           # the last unknown is a constant height
    known = M[:, list(fixed)] @ np.array(list(fixed.values()), float)
    use = y > 1 if cut else np.ones(len(t), bool)
    c, *_ = np.linalg.lstsq(A[use], (y - known)[use], rcond=None)
    out = np.zeros(N); out[list(fixed)] = list(fixed.values()); out[free] = c[:-1]
    return out, np.sqrt((((A @ c + known - y)[use]) ** 2).mean()), 1 - use.mean()
for top in (46, 47, 48, 49):
    print('  pitches to', top, 'Hz: miss %.2f, cut-off samples left out %.3f' % solve(second, top)[1:], '; with them the miss is %.2f' % solve(second, top, False)[1])
top = min((46, 47, 47.7, 48, 49), key=lambda q: solve(second, q)[1])
b, miss, _ = solve(second, top)
print('  used:', top, 'Hz, miss %.2f; begun 100 samples late: %.2f' % (miss, solve(second + 100, top)[1]))
for n in [65, 66, 67, *range(128, 140), 156]:
    print('  line', n, cp[n], '%.1f' % b[place_of[n]], 'Windows number', windows(n))
got = {n: b[q] for n, q in place_of.items()}
for lo, hi in ((40, 126), (128, 254)):
    d = np.array([got[n] - windows(n) for n in range(lo, hi + 1) if windows(n) is not None])
    print('lines %d to %d with a Windows number: %d, median off %+.2f, within 1.5: %d, 2.5: %d' % (lo, hi, len(d), np.median(d), (abs(d) < 1.5).sum(), (abs(d) < 2.5).sum()))
print('places 93 to 114, between lines 31 and 40:', b[93:115])
print('the last seven places, after line 254:', b[760:767])
print('lines 1 to 31:', b[0:93:3])
