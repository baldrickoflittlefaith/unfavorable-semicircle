"""Separate check: does FOND's left channel repeat every 258.196 s?   python lead_check.py FOND.webm
Left channel at 8,000 values a second. One 4 s piece is slid over the whole channel by plain correlation, forwards and backwards."""
import subprocess, sys, numpy as np
R = 8000
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-af", "pan=mono|c0=c0", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").copy()
x -= x.mean(); n = 1 << int(np.ceil(np.log2(len(x) + 4 * R))); X = np.fft.rfft(x, n); e = np.cumsum(np.r_[0, x.astype(float) ** 2]); L = 4 * R; E = np.sqrt(e[L:] - e[:-L])
print("seconds", round(len(x) / R, 2))
for t in (20, 111, 200):
    for name, p in (("forwards", x[t * R:t * R + L]), ("backwards", x[t * R:t * R + L][::-1])):
        c = np.fft.irfft(X * np.conj(np.fft.rfft(p, n)), n)[:len(E)] / E / np.linalg.norm(p); out = []
        d = c.copy()
        for _ in range(9): k = int(d.argmax()); out.append((round(k / R - t, 3), round(float(d[k]), 3))); d[max(0, k - R):k + R] = -1
        print(t, name, out)
