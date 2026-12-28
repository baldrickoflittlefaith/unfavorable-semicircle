"""Do the picture changes fall on sound events? Settings and pass marks are in CHECKS.txt, written first.
Usage: python -I sync.py WORK OUT   (WORK holds WINGSET.f32 and RETIO.f32, mono 44,100 Hz floats from ffmpeg)"""
import numpy as np, sys
from scipy.signal import stft, find_peaks
from scipy.ndimage import median_filter
W, OUT = sys.argv[1:3]; FS = 44100; HOP = 441

def rise(x):
    f, t, Z = stft(x, FS, 'hann', 2048, 2048 - HOP, boundary='zeros', padded=True)
    e = np.geomspace(60, 12000, 41); P = np.abs(Z) ** 2
    B = np.stack([P[(f >= a) & (f < b)].sum(0) if ((f >= a) & (f < b)).any() else P[np.abs(f - (a * b) ** .5).argmin()] for a, b in zip(e[:-1], e[1:])])
    D = 10 * np.log10(B + 1e-20); D = np.maximum(D, D.max() - 60)
    r = np.zeros(D.shape[1]); r[2:] = np.maximum(D[:, 2:] - D[:, :-2], 0).sum(0)
    return t, r - median_filter(r, 101)

def strongest(t, y, gap, n):
    i, _ = find_peaks(y); out = []
    for k in i[np.argsort(-y[i])]:
        if all(abs(t[k] - u) >= gap for u in out): out.append(t[k])
        if len(out) == n: break
    return np.sort(out)

def level(x):
    w = 2205; c = np.r_[0, np.cumsum(x.astype(float) ** 2)]; i = np.arange(0, len(x) - w, HOP)
    return (i + w / 2) / FS, 10 * np.log10((c[i + w] - c[i]) / w + 1e-12)

def beats(r, dt=.01):
    o = r / r.std(); g = np.exp(-.5 * (np.arange(-8, 9) * dt / .02) ** 2); o = np.convolve(o, g, 'same')
    z = o - o.mean(); ac = np.fft.irfft(np.abs(np.fft.rfft(z, 2 * len(z))) ** 2)[:len(z)]; ac /= ac[0]
    lag = np.arange(int(60 / 200 / dt), int(60 / 60 / dt) + 1)
    p = lag[(ac[lag] * np.exp(-.5 * np.log2(lag * dt / .5) ** 2)).argmax()]
    s = o.copy(); back = -np.ones(len(o), int); d = np.arange(-2 * p, -(p // 2) + 1); pen = -100 * np.log(-d / p) ** 2
    for i in range(len(o)):
        k = i + d; ok = k >= 0
        if ok.any():
            v = s[k[ok]] + pen[ok]; j = v.argmax()
            if v[j] > 0: s[i] = o[i] + v[j]; back[i] = k[ok][j]
    i = len(o) - p + s[-p:].argmax(); b = []
    while i >= 0: b.append(i); i = back[i]
    return np.array(b[::-1]) * dt, 60 / (p * dt), ac[p]

def test(name, ch, ev, N):
    T = N / 30; ev = np.sort(ev % T); E = np.r_[ev[-1] - T, ev, ev[0] + T]
    def score(c):
        i = np.searchsorted(E, c).clip(1, len(E) - 1); return np.minimum(c - E[i - 1], E[i] - c).mean()
    s = np.array([score(np.sort((ch + k) % N) / 30) for k in range(N)])
    share = (s[1:] <= s[0]).mean(); b = s.argmin(); b = b if b <= N / 2 else b - N
    print(f'{name}: {len(ch)} changes, {len(ev)} events | average distance {1000*s[0]:.0f} ms, shifted: mean {1000*s[1:].mean():.0f}, best 5% under {1000*np.percentile(s[1:], 5):.0f} | '
          f'shifts as good or better {100*share:.1f}% -> {"YES" if share < .05 else "no"} | best shift {b:+d} frames ({1000*s.min():.0f} ms)')
    return s
ev_out = open(OUT + '/sound-events.tsv', 'w'); ev_out.write('video\tkind\tseconds\n')
for v, N in (('WINGSET', 4281), ('RETIO', 6090)):
    x = np.fromfile(f'{W}/{v}.f32', np.float32); T = N / 30
    rows = [l.split('\t') for l in open(f'{OUT}/{v.lower()}-changes.tsv')][1:]
    ch = np.array([int(r[2 if v == 'WINGSET' else 1]) for r in rows])[1:]
    t, r = rise(x); t2, L = level(x); L5 = median_filter(L, 501); E = {}
    E['starts'] = strongest(t, r, .15, round(2 * T))
    print(f'\n{v}: sound {len(x)/FS:.2f} s, picture {T:.2f} s')
    test('MAIN sound starts', ch, E['starts'], N)
    E['loud spots'] = strongest(t2, L - L5, .3, round(T)); test('E1 loud spots', ch, E['loud spots'], N)
    if v == 'RETIO':
        E['beats'], bpm, ac = beats(r); print(f'   beat: {bpm:.1f} a minute, autocorrelation {ac:.3f}')
        test('E2 beats', ch, E['beats'], N)
        import os, re
        root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        os.path.exists(root + '/sources/web-finds/reddit/threads/4gcizc.md') or sys.exit("The Reddit thread 4gcizc is missing. To fetch it: python3 tools/get_threads.py 4gcizc")
        tom = open(root + '/sources/web-finds/reddit/threads/4gcizc.md').read().split('Offset Duration')[1].split('So what')[0]
        test("E4 sound starts, tomasfra's list", np.array([int(l.split()[0]) for l in tom.strip().splitlines()][1:]), E['starts'], N)
    else:
        up = L > np.median(L) + 6; st = [i for i in np.flatnonzero(up[1:] & ~up[:-1]) + 1 if i < 20 or not up[i - 20:i].any()]
        E['bursts'] = t2[st]; print('   bursts found:', len(st), np.round(t2[st], 1).tolist()[:40])
        if len(st) >= 10: test('E3 burst starts', ch, E['bursts'], N)
    for k, e in E.items():
        for z in e: ev_out.write(f'{v}\t{k}\t{z:.3f}\n')
