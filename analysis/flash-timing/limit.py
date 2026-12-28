"""Every sound in LIMIT's WebM: when, how high, and whether any two are the same recording. Marks in CHECKS.txt.
Usage: python -I limit.py WORK OUT   (WORK holds limit.s16, stereo 44,100 Hz 16-bit from ffmpeg)"""
import numpy as np, sys
from scipy.signal import resample_poly, stft
W, OUT = sys.argv[1:3]; FS = 44100
x = np.memmap(W + '/limit.s16', np.int16, 'r').reshape(-1, 2); n = len(x)
print('sound %.2f s' % (n / FS)); w = 2205; m = n // w
p = np.zeros(m); side = 0.; tot = 0.
for a in range(0, m, 2000):
    z = (np.asarray(x[a * w:min(a + 2000, m) * w], float) / 32768); p[a:a + len(z) // w] = (z ** 2).mean(1).reshape(-1, w).mean(1)
    side += ((z[:, 0] - z[:, 1]) ** 2).sum(); tot += (z ** 2).sum()
print('left minus right, share of energy: %.4f' % (side / tot)); L = 10 * np.log10(p + 1e-14); med = np.median(L)
print('level dB: median %.1f, 5%% %.1f, 95%% %.1f, top %.1f; exactly silent windows %.1f%%' % (med, *np.percentile(L, [5, 95]), L.max(), 100 * (p == 0).mean()))
line = med + 10 if med > -120 else -70.; print('line %.1f dBFS' % line)
on = np.flatnonzero(L > line); g = np.split(on, np.flatnonzero(np.diff(on) * .05 >= 2) + 1) if len(on) else []
S = [(i[0] * .05, (i[-1] + 1) * .05) for i in g]; big = [s for s in S if s[1] - s[0] >= .5]; clicks = [s for s in S if s[1] - s[0] < .5]
print(len(big), 'sounds,', len(clicks), 'clicks:', [(round(a, 2), round(b - a, 2)) for a, b in clicks][:60])
mono = []; rows = []
for a, b in big:
    z = (np.asarray(x[int(a * FS):int(b * FS)], float) / 32768).mean(1); f, t, Z = stft(z, FS, 'hann', 4096, 2048); P = (np.abs(Z) ** 2).mean(1)
    c = np.cumsum(P) / P.sum(); lo, mid, hi = (f[np.searchsorted(c, q)] for q in (.05, .5, .95))
    lev = 10 * np.log10((z ** 2).mean() + 1e-14); rows.append((a, b, b - a, lo, mid, hi, f[P.argmax()], lev)); mono.append(resample_poly(z, 1, 4).astype(np.float32))
hms = lambda s: '%d:%04.1f' % (s // 60, s % 60)
with open(OUT + '/limit-sounds.tsv', 'w') as fo:
    h = 'number\tstart\tend\tseconds\tlowest_Hz\tmiddle_Hz\thighest_Hz\tstrongest_Hz\tlevel_dB\tstart_seconds'; print(h); fo.write(h + '\n')
    for i, r in enumerate(rows, 1):
        l = f'{i}\t{hms(r[0])}\t{hms(r[1])}\t{r[2]:.2f}\t{r[3]:.0f}\t{r[4]:.0f}\t{r[5]:.0f}\t{r[6]:.0f}\t{r[7]:.1f}\t{r[0]:.2f}'; print(l); fo.write(l + '\n')
def match(a, b):
    if len(a) < len(b): a, b = b, a
    k = len(b) // 2; N = 1 << int(np.ceil(np.log2(len(a) + len(b)))); lag = np.arange(-(len(b) - k), len(a) - k + 1)
    c = np.fft.irfft(np.fft.rfft(a, N) * np.conj(np.fft.rfft(b, N)), N)[lag % N]
    ca, cb = (np.r_[0, np.cumsum(v.astype(float) ** 2)] for v in (a, b))
    s, e = np.maximum(lag, 0), np.minimum(lag + len(b), len(a)); ea, eb = ca[e] - ca[s], cb[e - lag] - cb[s - lag]
    r = np.abs(c) / np.sqrt(np.maximum(ea * eb, 1e-6 * ca[-1] * cb[-1])); j = r.argmax(); return float(r[j]), lag[j] / 11025
out = []
for i in range(len(mono)):
    for j in range(i + 1, len(mono)):
        r, l = match(mono[i], mono[j]); q, l2 = match(mono[i], mono[j][::-1]); out.append((max(r, q), i + 1, j + 1, r, q, l))
out.sort(reverse=True)
with open(OUT + '/limit-pairs.tsv', 'w') as fo:
    fo.write('first\tsecond\tmatch forwards\tmatch backwards\n'); [fo.write(f'{o[1]}\t{o[2]}\t{o[3]:.3f}\t{o[4]:.3f}\n') for o in out]
print(len(out), 'pairs; at 0.5 or more:', sum(o[0] >= .5 for o in out)); print([(o[1], o[2], round(o[3], 3), round(o[4], 3)) for o in out[:8]])
