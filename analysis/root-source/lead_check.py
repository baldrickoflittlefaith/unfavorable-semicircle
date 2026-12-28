"""The lead's own check. Decodes the three files afresh, lines them up by matching, and fits ROOT = a x (WebM copy) + b x (MP4 copy) between 25 and 400 Hz. Made from the WebM copy: a=1, b=0.
From the maker's file: both are needed. Beside it, the same fit for the mean of the two copies. python3 -B analysis/root-source/lead_check.py WEBM MP4 ROOT"""
import sys, subprocess, numpy as np
sr = 8000; n = sr * 60
def rd(f, t, d): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-t", str(d), "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
fr = np.fft.rfftfreq(n, 1 / sr); band = (fr > 25) & (fr < 400)
for t in (3000, 11000, 19000, 25000):
    V, A, R = rd(sys.argv[1], t, 62), rd(sys.argv[2], t, 62), rd(sys.argv[3], t, 62); v = np.fft.rfft(V[sr:sr+n] * np.hanning(n))
    def fit(x):   # best whole-sample shift, then the rest by the slope of the phase
        F = 2 ** 20; c = np.fft.irfft(np.fft.rfft(x, F) * np.fft.rfft(V[sr:sr+n], F).conj())[:2 * sr]; k = int(c.argmax()); z = np.fft.rfft(x[k:k+n] * np.hanning(n))
        for _ in range(3): w = z * v.conj() * band; g = np.linspace(-.6, .6, 1201); q = [(w * np.exp(2j * np.pi * fr * s / sr)).sum().real for s in g]; z = z * np.exp(2j * np.pi * fr * g[int(np.argmax(q))] / sr)
        return z[band]
    a, r, v0 = fit(A), fit(R), v[band]
    S = lambda y: np.linalg.lstsq(np.r_[np.c_[v0, a].real, np.c_[v0, a].imag], np.r_[y.real, y.imag], rcond=None)[0]
    print(f"{t} s: ROOT = {S(r)[0]:.2f} x WebM + {S(r)[1]:.2f} x MP4 | left over against WebM {np.linalg.norm(r - v0) / np.linalg.norm(a - v0):.2f}, against MP4 {np.linalg.norm(r - a) / np.linalg.norm(a - v0):.2f} (1 = the two copies' own difference) | mean of the copies: {S((v0 + a) / 2)[0]:.2f}, {S((v0 + a) / 2)[1]:.2f}")
