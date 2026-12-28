"""DELOCK against records of 'Homesick', pitch and time free of each other (control for claim A). Usage: python -B record_two.py WORK > record_two.txt"""
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import stft, resample_poly
W = sys.argv[1]; R = 11025; HOP = 512; BPO = 36
rd = lambda f: resample_poly(wavfile.read(f)[1] / 32768., 1, 4)
def lg(x):                      # bands of a third of a semitone, 90 to 3,000 Hz, less the running mean: the notes, not the tone colour
    q, t, Z = stft(x, R, nperseg=4096, noverlap=4096 - HOP); A = np.abs(Z) ** 2; ed = 90 * 2 ** (np.arange(5 * BPO + 1) / BPO); cs = np.vstack([np.zeros(A.shape[1]), np.cumsum(A, 0)]); i = ed / q[1] + .5; a = i.astype(int); w = (i - a)[:, None]
    L = np.log(np.maximum(np.diff(cs[a] * (1 - w) + cs[a + 1] * w, axis=0) / np.diff(ed)[:, None], 0) + 1e-9); k = np.ones(25) / 25; return L - np.apply_along_axis(lambda v: np.convolve(v, k, "same"), 0, L)
def warp(P, T): i = np.linspace(0, P.shape[1] - 1.001, T); a = i.astype(int); w = i - a; return P[:, a] * (1 - w) + P[:, a + 1] * w
D = lg(rd(W + "/delock.wav")); ps = int(40 * R / HOP); PL = int(40 * R / HOP); Q = D[:, ps:ps + PL]
for h in ("h1", "h2", "h3", "h4"):
    X = lg(rd(f"{W}/other/{h}.wav")); best = []
    for u in np.arange(.45, 1.31, .01):          # time in the record for a second of DELOCK
        T = int(PL * u); q = warp(Q, T); n = X.shape[1] + T; FQ = np.fft.rfft(q[:, ::-1], n, axis=1); FX = np.fft.rfft(X, n, axis=1); E = np.r_[0, np.cumsum((X ** 2).sum(0))]; e = E[T:] - E[:-T]
        for c in range(-54, 19):                 # DELOCK's pitch less the record's, in thirds of a semitone
            a, b = (FQ[:len(q) + c], FX[-c:]) if c <= 0 else (FQ[c:], FX[:-c]); r = np.fft.irfft((a * b).sum(0), n)[T - 1:X.shape[1]]; m = min(len(r), len(e)); r = r[:m] / np.sqrt(e[:m] * (q ** 2).sum()); k = int(r.argmax()); best.append((round(float(r[k]), 3), round(float(u), 2), round(c / 3, 1), round(k * HOP / R, 1)))
    best.sort(reverse=True); far = next(b for b in best if abs(b[1] - best[0][1]) > .03 or abs(b[2] - best[0][2]) > .7); print(h, "likeness, time in the record for one second, semitones, start in the record of DELOCK's 40 s:", best[0], "| next, elsewhere:", far, flush=True)
