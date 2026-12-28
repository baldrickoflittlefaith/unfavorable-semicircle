"""A known tune (Frere Jacques, traditional; first 14 notes) laid into RUN a quarter-tone off, and read back (CHECKS.txt, 1f).
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-song/tune.py RUN.mp4 > analysis/run-song/tune.txt      (project folder; numpy, scipy, ffmpeg)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt
from loop import load, predict, fixed, r
z = resample_poly(load(sys.argv[1]), 1, 10, axis=0); bp = sosfiltfilt(butter(4, [60, 500], "band", fs=r, output="sos"), z.mean(1)); tune = np.array([0, 2, 4, 0, 0, 2, 4, 0, 4, 5, 7, 4, 5, 7]); hz = lambda m: 440 * 2 ** ((m - 69) / 12); rg = np.random.default_rng(3); t = np.arange(len(z)) / r
def read(y, a, d):
    o = []
    for k in range(len(tune)):
        s = y[int((a + k * d) * r):int((a + (k + 1) * d) * r)]; P = np.abs(np.fft.rfft(s * np.hanning(len(s)), 8 * len(s))); F = np.fft.rfftfreq(8 * len(s), 1 / r); v = []
        for m in range(53, 70): i = abs(69 + 12 * np.log2(np.maximum(F, 1) / 440) - m - .5); v.append(P[i < .3].max() / np.median(P[i < 2]))
        o.append(53 + int(np.argmax(v)))
    return np.array(o)
print("notes of 14 read rightly out of 17 pitches (luck 0.8), mean of 12 placings and keys; notes of 0.9 s: sum | echo subtracted (0:11 to 0:24: loop subtracted)")
for a, b, T in ((10.8, 24.0, 33287), (24.6, 37.6, 33287), (48.5, 94.8, 33215), (116.4, 127.6 + 4, 33158)):
    for lev in (-9, -13, -19):
        A = []
        for _ in range(12):
            m = rg.integers(55, 62) + tune; s = rg.uniform(a, max(a + .05, b - 12.7)); y = z.copy()
            for k, q in enumerate(m): i = slice(int((s + .9 * k) * r), int((s + .9 * (k + 1)) * r)); y[i] += (np.sqrt(2) * bp[i].std() * 10 ** (lev / 20) * np.sin(2 * np.pi * hz(q + .5) * t[i]))[:, None]
            w = (fixed if a < 12 else predict)(y, a, b, T); A.append([(read(v.mean(1), s, .9) == m).sum() for v in (y, w)])
        print(f"   {a} to {b} s, {lev} dB against the band: {np.mean(A, 0)[0]:.1f} | {np.mean(A, 0)[1]:.1f}")
