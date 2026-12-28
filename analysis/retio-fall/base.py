"""base.py : what the other scripts of this folder share. Run from the project folder; RECORD (sound of the public video of the record) is the first argument of each script."""
import sys, glob, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, stft, istft
from scipy.ndimage import gaussian_filter1d as gf, uniform_filter1d as uf
R = 44100; F = glob.glob("one-offs/second-channel/RETIO*.webm")[0]; D = 3811; N, H = 8192, 1024      # the record begins 3,811 samples after RETIO
def snd(f): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)
K9 = 900; WIN = np.sin(np.pi * (np.arange(N) + .5) / N) ** 2
def spec(x):
    """spectrogram, only up to 4,840 Hz, to spare memory; column i is centred on sample i * H"""
    x = np.r_[np.zeros(N // 2), x, np.zeros(N)]; n = (len(x) - N) // H; X = np.empty((K9, n), "c8")
    for i in range(n): X[:, i] = np.fft.rfft(x[i * H:i * H + N] * WIN)[:K9]
    return np.arange(K9) * R / N, np.arange(n) * H / R, X
def inv(X, n):
    """back to n samples; the windows overlap by seven eighths and add up to 4"""
    o = np.zeros(X.shape[1] * H + 2 * N); F_ = np.zeros(N // 2 + 1, complex)
    for i in range(X.shape[1]): F_[:K9] = X[:, i]; o[i * H:i * H + N] += np.fft.irfft(F_, N)
    o = o[N // 2:] / 4; return np.r_[o, np.zeros(n)][:n]
def load(rec):
    a = snd(F); b = np.r_[np.zeros(D), snd(rec)][:len(a)]; return a, np.r_[b, np.zeros(len(a) - len(b))]
v0, v1, v2, M = .23143868, .03353272, -.01450443, 149.96
def old(s): u = np.asarray(s, float) - M; return v0 * u + v1 * u ** 2 / 100 + v2 * u ** 3 / 7500       # semitones fallen, fitted earlier on 98 to 202 s (analysis/retio-rest/straight.py)
def lowered(b):
    """the record at 0.7995 of its pitch and 1.0018 of its length, begun with the record: resampled, then its time put right by laying pieces (own code; for a mask only)"""
    q, L = .7995, 4096; n = int((len(b) - D) * 1.0018); out = np.zeros(len(b) + D + 4 * L); w = np.hanning(L) / 2; g = np.arange(L) * q; e = np.r_[b, np.zeros(2 * L)]; k = np.arange(L + 2)
    for s in range(0, n - L, L // 4): c = s / 1.0018 + D; i = int(c); out[D + s:D + s + L] += np.interp(c - i + g, k, e[i:i + L + 2]) * w
    return out[:len(b)]
def subtract(X, Y): Hh = (X * Y.conj()).sum(1) / ((np.abs(Y) ** 2).sum(1) + 1e-12); return X - Hh[:, None] * Y
def stands(Y):
    """how far a reference stands out from its own surroundings (a third of an octave wide, 2 s long)"""
    L = np.log(np.abs(Y) ** 2 + 1e-9); return np.exp(np.clip(L - np.log(gf(gf(np.abs(Y) ** 2, 12, axis=0), 2 * R / H / 2, axis=1) + 1e-9), -20, 20))
def mask(E, depth):
    """gain 0.1 to 1: low where a reference is strong"""
    return np.maximum(np.prod([1 / (1 + e * d) for e, d in zip(E, depth)], 0), .1)
