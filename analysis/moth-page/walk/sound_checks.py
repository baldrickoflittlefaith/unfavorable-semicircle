"""Checks of MOTH's sound. Run from the project folder: OMP_NUM_THREADS=1 nice python -B analysis/moth-page/walk/sound_checks.py VIDEO_OF_MOTH_0 WORKFOLDER > analysis/moth-page/walk/sound_checks.txt
Needs numpy, scipy, ffmpeg. The community's file is sources/community-wiki/docs/moth.slide.flac."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import correlate, find_peaks, resample_poly, welch
V, W = sys.argv[1:3]; sr = 44100
def read(src, at, long):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(at), "-t", str(long), "-i", src, "-map", "0:a:0", W + "/c.wav"], check=True); x = wavfile.read(W + "/c.wav")[1]; return x.astype(np.float32) / (32768 if x.dtype.kind == "i" else 1)
o, s, f = read(V, 0, 20), read(V, 6890, 700), read("sources/community-wiki/docs/moth.slide.flac", 0, 100)
q = np.flatnonzero(np.abs(o).max(1) > 1e-3); print("opening: last sound at %.3f s" % (q[-1] / sr)); o = o[:int(14.6 * sr)]
q = np.flatnonzero(np.abs(s).max(1) > 1e-3); print("second stretch: %.3f to %.3f s" % (6890 + q[0] / sr, 6890 + q[-1] / sr)); s = s[q[0]:q[-1] + 1]
for n, x in (("opening", o), ("second stretch", s)):
    F, P = welch(x[:, 0], sr, nperseg=8192); L = lambda a: 10 * np.log10(P[(F >= a) & (F < a + 500)].mean())
    print(f"{n}: likeness of left and right {np.corrcoef(x.T)[0, 1]:.4f}; share of samples beyond 0.9 of the limit {(np.abs(x) > .9).mean():.2f}; level in dB at 15, 16, 17, 18, 19, 20 kHz", [round(float(L(a)), 1) for a in range(15000, 20001, 1000)])
F, P = welch(o[int(.6 * sr):, 0], sr, nperseg=1 << 17); k = (F > 20) & (F < 700); d = 10 * np.log10(P[k]); d -= d.max(); p, _ = find_peaks(d, height=-12, distance=20); print("tones of the opening within 12 dB of the strongest, Hz:", F[k][p].round(1).tolist())
for c in (0, 1):
    z, out = resample_poly(s[:, c], 1, 10), []
    for t in (5, 20, 36, 50, 62):
        w = f[int(t * sr):int(t * sr) + 20000, c]; lo = int(t * sr) - 3 * sr if t > 3 else 0; h = z[lo:lo + 20000 + 6 * sr]; r = correlate(h, w, "valid", method="fft") / np.sqrt(np.convolve(h ** 2, np.ones(len(w)), "valid") * (w ** 2).sum()); out.append(round(float(r.max()), 3))
    w = f[int(30 * sr):int(30 * sr) + 20000, c]; h = z[int(45 * sr):int(60 * sr)]; r = correlate(h, w, "valid", method="fft") / np.sqrt(np.convolve(h ** 2, np.ones(len(w)), "valid") * (w ** 2).sum())
    print("community's file against the second stretch ten times faster, channel", c, "at 5, 20, 36, 50, 62 s:", out, "; wrong place:", round(float(r.max()), 3))
