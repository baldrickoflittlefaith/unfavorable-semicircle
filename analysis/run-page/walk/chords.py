"""Second version of tests B and C (see the changes in CHECKS.txt): RUN's long notes, their tuning, the period of its wave, and NODE's melody beside them.
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-page/walk/chords.py > analysis/run-page/walk/chords.txt      (project folder; numpy, scipy, ffmpeg)"""
import sys; sys.path.insert(0, "analysis/run-page/walk")
import numpy as np
from scipy.signal import find_peaks
from song import snd, T, N, R, FORM
nm = "C C# D D# E F F# G G# A A# B".split(); name = lambda m: nm[m % 12] + str(m // 12 - 1); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
MID = np.arange(36, 85); W = int(1.5 * R); F = np.fft.rfftfreq(4 * W, 1 / R); HOP = .25
def frames(x): return np.array([np.abs(np.fft.rfft(x[k:k + W] * np.hanning(W), 4 * W)) ** 2 for k in range(0, len(x) - W, int(HOP * R))])
def band(P, m, w=.3): a, b = np.searchsorted(F, [hz(m - w), hz(m + w)]); return P[:, a:max(b, a + 1)].max(1)
x = snd(T + "♐RUN.mp4", 48, 97.4); P = frames(x); t = 48 + .75 + np.arange(len(P)) * HOP
S = np.array([10 * np.log10(band(P, m) / (.5 * (band(P, m - .5, .15) + band(P, m + .5, .15)))) for m in MID])
print("B. RUN's long notes from 0:48. Strength over the quarter-tones beside them, 6 dB or more for 2 s or more (middle of the window: from, to)")
for m, s in sorted(zip(MID, S), key=lambda q: q[0]):
    on = np.r_[0, (s >= 6).astype(int), 0]; a = np.flatnonzero(np.diff(on) == 1); b = np.flatnonzero(np.diff(on) == -1); g = [(round(t[i], 1), round(t[j - 1], 1)) for i, j in zip(a, b) if (j - i) * HOP >= 2]
    if g: print(f"   {name(m):4s} {hz(m):7.1f} Hz, {sum(q - p for p, q in g):5.1f} s:", *g)
def tuning(P, A, B):
    z = 0; w = 0; rnd = 0; rg = np.random.default_rng(2)
    a, b = np.searchsorted(F, [60, 1000])
    for p in P:
        d = 10 * np.log10(p[a:b] + 1e-9); k, _ = find_peaks(d, distance=8); k = k[np.argsort(d[k])[::-1][:12]] + a; l, n, h = (10 * np.log10(p[k + j] + 1e-9) for j in (-1, 0, 1)); f = (k + .5 * (l - h) / (l - 2 * n + h)) * R / (4 * W); q = np.sqrt(p[k]); c = 12 * np.log2(f / 440) ; z += (q * np.exp(2j * np.pi * c)).sum(); rnd += (q * np.exp(2j * np.pi * rg.uniform(0, 1, len(c)))).sum(); w += q.sum()
    return round(abs(z / w), 2), round(float(np.angle(z) * 50 / np.pi), 1), round(abs(rnd / w), 2)
print("\nTUNING (R, hundredths of a semitone from A = 440, R of random pitches)")
for a, b in ((10, 29), (48, 95), (95, 128), (128, 145)): print(f"   RUN {a} to {b} s:", tuning(frames(snd(T + "♐RUN.mp4", a, b - a)), 0, 0))
mel = snd(N, 8219.37, 11.26); print("   NODE's melody:", tuning(frames(mel), 0, 0))
print("\nCHORDS: the present notes in steps of 1 s, 0:49 to 1:36")
for s in np.arange(49, 96, 1.): k = int((s - 48.75) / HOP); print(f"   {s:.0f} s:", *[name(m) for m, v in zip(MID, S[:, max(k - 1, 0):k + 2].mean(1)) if v >= 6])
print("\nC. PERIOD of RUN's wave, stretches of 6 s (samples at 44,100, seconds, height of the peak)")
import subprocess
raw = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", T + "♐RUN.mp4", "-t", "150", "-map", "0:a:0", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
def wave(y, lo=.3, hi=3.):
    n = len(y); y = y - y.mean(); r = np.fft.irfft(np.abs(np.fft.rfft(y, 2 * n)) ** 2)[:n]; r = r / r[0] / (1 - np.arange(n) / n); a, b = int(lo * 44100), int(hi * 44100); k = a + int(r[a:b].argmax()); return k, round(k / 44100, 4), round(float(r[k]), 2)
for s in range(10, 140, 6): print(f"   {s} s:", *wave(raw[s * 44100:(s + 6) * 44100], .3, 1.))
