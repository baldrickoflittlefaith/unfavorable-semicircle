"""Added after limit.py: sounds 1-6 and 19-24 of LIMIT have the same lengths and spacing, but their waves do not match.
Compares them as spectrograms (all 276 pairs), then as short pieces of wave in one band.
Usage: python -I limit_repeat.py WORK OUT"""
import numpy as np, sys
from scipy.signal import stft, butter, sosfiltfilt
W, OUT = sys.argv[1:3]; FS = 44100
x = np.memmap(W + '/limit.s16', np.int16, 'r').reshape(-1, 2)
r = [l.split('\t') for l in open(OUT + '/limit-sounds.tsv')][1:]; T = [float(q[9]) for q in r]; D = [float(q[3]) for q in r]
cut = lambda s, d: (np.asarray(x[int((s - .3) * FS):int((s + d + .3) * FS)], float) / 32768).sum(1)
def spec(z):
    f, t, Z = stft(z, FS, 'hann', 2048, 2048 - 882)
    return np.log10(np.stack([v.mean(0) for v in np.array_split(np.abs(Z[3:380]) ** 2, 60)]) + 1e-8)
def match(A, B):
    if A.shape[1] < B.shape[1]: A, B = B, A
    n = B.shape[1]; best = (-1, 0)
    for k in range(-(n // 2), A.shape[1] - n // 2 + 1):
        a = A[:, max(0, k):min(A.shape[1], k + n)]; b = B[:, max(0, -k):max(0, -k) + a.shape[1]]
        a = a - a.mean(1, keepdims=True); b = b - b.mean(1, keepdims=True)
        best = max(best, (round(float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-9)), 3), k * .02))
    return best
S = [spec(cut(s, d)) for s, d in zip(T, D)]; o = sorted([(*match(S[i], S[j]), i + 1, j + 1) for i in range(len(S)) for j in range(i + 1, len(S))], reverse=True)
print('spectrogram match, best pairs (first, second, match):', [(a, b, m) for m, _, a, b in o[:12]], 'middle of all', round(float(np.median([v[0] for v in o])), 2))
sos = butter(4, [300, 2000], 'band', fs=FS, output='sos'); n = int(.1 * FS); pad = int(.08 * FS)
def pieces(i, j, shift=0.):
    A = sosfiltfilt(sos, cut(T[i], D[i])); B = sosfiltfilt(sos, cut(T[j], D[j])); v = []
    for a in np.arange(1, min(D[i], D[j]) - 4, .25):
        p = A[int(a * FS):][:n]; q = B[int((a + shift) * FS) - pad:][:n + 2 * pad]; c = np.correlate(q, p, 'valid')
        cs = np.r_[0, np.cumsum(q ** 2)]; v.append(np.abs(c / np.sqrt((p ** 2).sum() * (cs[n:] - cs[:-n]) + 1e-20)).max())
    return np.median(v)
for i in range(6):
    print(f'  {i+1} and {i+19}: start apart {T[i+18]-T[i]:.2f} s, lengths {D[i]:.2f} and {D[i+18]:.2f}, 0.1 s pieces match {pieces(i, i+18):.2f}, against a wrong place (2 s on) {pieces(i, i+18, 2.):.2f}')
