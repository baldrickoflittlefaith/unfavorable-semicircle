"""HARVEST's soundtrack: one check for each main statement, with only the words of its page.
Lines marked NOT ON THE PAGE, the equal pitches and the source of the 36 clips were taken from the project's programs after the first run, and have since been added to the page.
FOLDER holds harvest.s16, redloc.s16 and alphabet.s16, from the videos HARVEST, REDLOC and number 100453 of the original series (ffmpeg -nostdin -i FILE -map 0:a -ar 44100 -f s16le). The sound stays on disk and is read ten minutes at a time.
python -B harvest_sound_by_hand.py FOLDER viewer/review/segments.json"""
import json, os, resource, sys
import numpy as np
from scipy.fft import irfft, next_fast_len, rfft
from scipy.signal import resample_poly
D = sys.argv[1] + '/'; R = 44100; SIZE = os.path.getsize(D + 'harvest.s16') // 2; END = SIZE / R
read = lambda a, n: np.fromfile(D + 'harvest.s16', '<i2', max(0, min(n, SIZE - a)), offset=2 * a)
sec = lambda t: sum(float(x) * 60 ** k for k, x in enumerate(reversed(t.split(':')))); clock = lambda t: '%d:%02d:%04.1f' % (t // 3600, t % 3600 // 60, t % 60)
def get(t, n): return read(int(round(t * R)), int(round(n * R))).astype(np.float32) / 32768
low = lambda x, d=8: resample_poly(x, 1, d).astype(np.float32)
like = lambda a, b: float(np.corrcoef(a, b)[0, 1])
def curve(q, B):
    """likeness of q with every place of B"""
    m = len(q); q = q - q.mean(); q = q / np.sqrt((q * q).sum()); N = next_fast_len(len(B) + m); B = B.astype(np.float64); c = irfft(rfft(B, N) * np.conj(rfft(q, N)), N)[:len(B) - m + 1]
    a, e = np.r_[0, np.cumsum(B)], np.r_[0, np.cumsum(B * B)]; v = e[m:] - e[:-m] - (a[m:] - a[:-m]) ** 2 / m; return np.where(v > m * 1e-7, c / np.sqrt(np.maximum(v, 1e-9)), 0)
def whole(q, d=9, part=600):
    """the same with the whole soundtrack, in parts; gives (time, likeness) of the best place in every 2 seconds"""
    out = []; r = R // d
    for t in range(0, int(END), part):
        c = curve(q, low(get(t, part + len(q) / r), d))[:part * r]
        for k in range(0, len(c), 2 * r): j = k + int(abs(c[k:k + 2 * r]).argmax()); out.append((t + j / r, float(c[j])))
    return np.array(out)
def even(x, r, lo=40, hi=950, w=10):
    """NOT ON THE PAGE when it was read: every pitch from lo to hi Hz gets the same strength, by the mean over w Hz around it"""
    n = next_fast_len(len(x) + 1000); X = rfft(x.astype(np.float64), n); f = np.arange(len(X)) * r / n; h = max(2, int(w / 2 * n / r)); s = np.cumsum(np.r_[0, abs(X) ** 2]); i = np.arange(len(X)); a, b = np.maximum(i - h, 0), np.minimum(i + h, len(X))
    X /= np.sqrt((s[b] - s[a]) / (b - a)) + 1e-9; X[(f < lo) | (f > hi)] = 0; x = irfft(X, n)[:len(x)]; return (x / x.std()).astype(np.float32)
print('== LEVEL'); lev = np.array([np.sqrt((get(t, 1).astype(float) ** 2).mean()) for t in range(int(END))]); on = np.flatnonzero(lev > 1e-3); print('last second with sound', clock(on[-1] + 1))
g = np.array([np.sqrt((get(24200 + k / 2, .5).astype(float) ** 2).mean()) for k in range(800)]); q = 24200 + np.flatnonzero(g < np.median(g) / 4) / 2; print('quiet from', clock(q[0]), 'to', clock(q[-1] + .5), '| weaker by %.0f' % (np.median(g) / np.median(g[g < np.median(g) / 4])))
print('== LONG RECORDING, taken from the play that begins at 1:59:33.1'); T = sec('1:59:33.11')
q = low(get(T + 3, 6), 9); w = whole(q); back = whole(q[::-1]); lim = abs(back[:, 1]).max(); hit = w[abs(w[:, 1]) > max(.2, 1.3 * lim)]; print('seconds 3 to 9 found at', len(hit), 'places above', round(max(.2, 1.3 * lim), 2), '| backwards at most %.2f' % lim)
starts = []
for t, v in hit:
    if not starts or t - starts[-1][0] > 4: starts.append((t, v))
    elif abs(v) > abs(starts[-1][1]): starts[-1] = (t, v)
rows = []; long = [even(low(get(T + k, 8), 20), 2205) for k in range(1, 541, 2)]
for t, v in starts:                                       # follow in steps of two seconds, stop when three windows of 8 s in a row do not fit
    s0 = t - 3; bad = 0; n = 1
    for i, q in enumerate(long):
        ok = abs(curve(q[100:-100], even(low(get(s0 + 1 + 2 * i, 8), 20), 2205))).max() > .15; bad = 0 if ok else bad + 1; n = 1 + 2 * i + 8 if ok else n
        if bad == 3: break
    rows.append((s0, n - 2.89))
print('plays', len(rows)); print('  ' + ', '.join('%s about %.0f s' % (clock(a), n) for a, n in rows))
inside = np.zeros(len(lev), bool)
for a, n in rows: inside[int(a + 3):int(a + n - 3)] = True
d = 20 * np.log10(np.maximum(lev, 1e-9)); s = np.arange(len(lev)) <= on[-1]; print('  level of single seconds, middle: %.1f dB in the plays, %.1f dB elsewhere' % (np.median(d[inside]), np.median(d[~inside & s])))
print('== REDLOC'); red = np.fromfile(D + 'redloc.s16', '<i2').astype(np.float32) / 32768
def slowed(f): return low(np.interp(np.arange(int(len(red) * f / 4)) * 4 / f, np.arange(len(red)), red), 5)
def pieces(f, rev, way):
    out = []; B = way(slowed(f))
    for k in range(27):
        x = way(low(get(T + 5 + 20 * k, 20), 20)); c = curve(x[::-1] if rev else x, B); j = int(abs(c).argmax()); out.append((j / 2205 - (5 + 20 * k + 1.03), float(c[j])))
    return np.array(out)
for name, way in (('as the page says', lambda x: x), ('every pitch from 40 to 950 Hz made equal', lambda x: even(x, 2205))):
    print(' ', name)
    for f in (2.0503, 2.0, 2.04, 2.06): p = pieces(f, False, way); print('    %.4f times: %d of 27 within 0.1 s, median likeness %.3f' % (f, (abs(p[:, 0]) < .1).sum(), np.median(abs(p[:, 1]))))
    p = pieces(2.0503, True, way); print('    backwards: %d of 27, highest likeness %.3f' % ((abs(p[:, 0]) < .1).sum(), abs(p[:, 1]).max()))
print('== SLOWEST LAYER')
def fast(f, d=4):
    """the whole soundtrack f times as fast, at 44,100 / d values a second: averages of f * d samples"""
    step = f * d; n = int(SIZE / step); out = np.zeros(n, np.float32)
    for a in range(0, n, 100000):
        b = min(n, a + 100000); i0 = int(a * step); x = read(i0, int(b * step) + 2 - i0) / 32768.; c = np.r_[0, np.cumsum(x)]; out[a:b] = np.diff(np.interp(np.arange(a, b + 1) * step - i0, np.arange(len(c)), c)) / step
    return out
less = lambda x: x - np.convolve(x, np.ones(441) / 441, 'same')
F = {f: less(fast(f)) for f in (70.56, 70.2, 72.0)}; A = sec('2:52:49')
def line(t0, n, f, rev=False):
    got = []
    for k in range(n): x = less(low(get(t0 + 10 * k, 10), 4)); c = curve(x[::-1] if rev else x, F[f]); j = int(abs(c).argmax()); got.append((j / (R / 4) - 10 * k, float(c[j])))
    got = np.array(got); best = max(range(n), key=lambda i: (abs(got[:, 0] - got[i, 0]) < .01).sum()); return (abs(got[:, 0] - got[best, 0]) < .01).sum(), got[best, 0], got
for name, t0, n in (('first tones, play from 2:52:49', A, 17), ('second tones, seconds 71 to 171 of the play from 5:54:21.9', 21332.87, 10), ('second tones, first 60 seconds, play from 2:14:51', 8091.0, 6)):
    for f in F: k, o, got = line(t0, n, f); print('  %s, %.2f times: %d of %d on one line; the first piece at %.2f s of the fast sound = %s; median likeness %.2f' % (name, f, k, n, o, clock(max(0, o * f)), np.median(got[:, 1])))
    print('  %s, backwards: %d of %d, strongest %.2f' % (name, line(t0, n, 70.56, True)[0], n, abs(line(t0, n, 70.56, True)[2][:, 1]).max()))
x = less(low(get(21364.5, 20), 4)); c = curve(x, F[70.56]); j = int(abs(c).argmax()); print('  20 s from 5:56:04.5 lie at', clock(j / (R / 4) * 70.56), 'with likeness %.2f' % c[j], '| calculated', clock(21646.7 + 102.6 * 70.56))
for name, t0, n in (('first tones', A, 17), ('second tones, seconds 71 to 171', 21332.87, 10), ('second tones, seconds 0 to 60', 8091.0, 6)):           # the same with equal pitches
    e = {f: even(low(F[f], 5), 2205) for f in F}
    for f in F: g = np.array([(lambda c: (int(abs(c).argmax()) / 2205 - 10 * k, float(c[abs(c).argmax()])))(curve(even(low(get(t0 + 10 * k, 10), 20), 2205), e[f])) for k in range(n)]); print('  %s, equal pitches, %.2f times: %d of %d on one line, median likeness %.2f' % (name, f, max((abs(g[:, 0] - o) < .01).sum() for o in g[:, 0]), n, np.median(g[:, 1])))
print('  625 Hz: power at 625 Hz against 600 to 650 Hz, 8:02 to 8:04:', end=' '); s = abs(rfft(get(28920, 120))) ** 2; print('%.0f times the median' % (s[75000 - 30:75000 + 31].max() / np.median(s[72000:78000])))
print('== NUMBER FORMAT, 8:02 to 8:04'); x = get(28920, 120); best = None
for o in np.arange(0, 8.82, .42):
    v = x[(np.arange(int((len(x) - 20) / 8.82)) * 8.82 + o + .5).astype(int)]; best = max(best, (float(abs(np.diff(v)).mean()), o)) if best else (float(abs(np.diff(v)).mean()), o)
v = np.interp(np.arange(int((len(x) - 20) / 8.82)) * 8.82 + best[1], np.arange(len(x)), x)
for name, lo, hi in (('lowest to highest value', v.min(), v.max()), ('0.1 to 99.9 per cent of the values', *np.percentile(v, (.1, 99.9)))):
    u = (v - lo) / (hi - lo)
    for th in (.25,):
        a, b, c, d = u[:-3], u[1:-2], u[2:-1], u[3:]; i = np.flatnonzero((a < th) & (b < th) & (d < th) & (c > .4)); h = c[i] - (a[i] + b[i] + d[i]) / 3
        print('  range from %s: one high among three low %d times, height %.1f%%, within 65 to 75%% %.1f%%, above 80%% %.2f%%' % (name, len(i), 100 * np.median(h), 100 * ((h > .65) & (h < .75)).mean(), 100 * (h > .8).mean()))
h = np.bincount(np.round(v * 327.68).astype(int) + 328, minlength=657); lo, hi = (h[:328].argmax() - 328) / 327.68, h[328:].argmax() / 327.68; u = (v - lo) / (hi - lo); a, b, c, d = u[:-3], u[1:-2], u[2:-1], u[3:]; ok = (abs(a) < .04) & (abs(b) < .04) & (abs(d) < .04) & (c > .4); r = max(range(4), key=lambda r: ok[r::4].sum()); g = c[r::4][ok[r::4]]
print('  NOT ON THE PAGE: the three low points within 4%%, the high one always at the same place of four, range from the most frequent low value (%.2f) to the most frequent high one (%.2f): %d times, median height %.1f%%, within 65 to 75%% %.1f%%, above 80%% %.2f%%' % (lo, hi, len(g), 100 * np.median(g), 100 * ((g > .65) & (g < .75)).mean(), 100 * (g > .8).mean()))
print('== SHAPES'); f1 = fast(70.56, 1); m = f1[int(sec('5:45:00') * 625):int(sec('5:55:00') * 625)].astype(float); cc = {k: like(m[k:], m[:-k]) for k in list(range(210, 232)) + list(range(430, 452))}; print('  likeness of 5:45 to 5:55 with itself moved by', {k: round(cc[k], 3) for k in (218, 219, 220, 221, 222, 223, 439, 440, 441, 442, 443)}); del f1
print('== PASSAGE OF 29 SECONDS'); P = [sec(t) for t in ('0:10:18', '0:56:36', '1:01:06', '2:12:09', '2:55:15', '4:14:21', '4:57:26')]; q = low(get(P[2] + 1, 26))
for t in P: c = curve(q, low(get(t - 2, 34))); j = int(abs(c).argmax()); print('  %s: %.2f at %+.2f s' % (clock(t), c[j], j / (R / 8) - 3), end=';')
z = [abs(curve(q, low(get(t, 34)))).max() for t in np.random.default_rng(1).uniform(100, 33000, 40)]; print('\n  40 random places: at most %.2f, median %.2f' % (max(z), np.median(z)))
print('== THE VOICE. The page does not say where the 36 clips are: they are cut from alphabet.s16 at the times of SEGMENTS'); W = np.fromfile(D + 'alphabet.s16', '<i2').astype(np.float32) / 32768
band = lambda x: even(low(x, 10), 4410, 90, 1700, 100); clips = {s['letter']: band(W[int(s['start'] * R):int((s['start'] + max(.3, s['length'])) * R)])[20:-20] for s in json.load(open(sys.argv[2]))}
def hear(t): B = band(get(max(0, t - 1.5), 4)); return sorted(((float(abs(curve(q, B)).max()), c) for c, q in clips.items()), reverse=True)
for t in '0:00:01 0:06:57 0:12:18 0:35:08 1:08:49 3:21:16 4:20:06 4:44:33 6:13:34 6:20:32 6:25:38 6:33:05 6:38:52 0:17:05'.split(): h = hear(sec(t)); print('  %s %s %.2f, next %s %.2f' % (t, h[0][1], h[0][0], h[1][1], h[1][0]), end=';')
z = [hear(t)[0] for t in np.random.default_rng(2).uniform(100, 33000, 100)]; print('\n  100 random places: best of the 36 clips %.2f in the middle, %.2f at most; C is the best at %d' % (np.median([v for v, _ in z]), max(z)[0], sum(c == 'C' for _, c in z)))
print('highest memory in use %.2f GB' % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))
