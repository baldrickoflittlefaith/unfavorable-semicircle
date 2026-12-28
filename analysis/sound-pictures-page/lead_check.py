"""The lead's own check of the right channel's repeat. python3 -B analysis/sound-pictures-page/lead_check.py LOCKVIDEO"""
import sys, subprocess, numpy as np
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
for t in range(120, 1600, 180):
    s = x[t*48000:(t+20)*48000]; s = s - s.mean(); n = len(s); F = 2 ** 21; A = np.fft.rfft(s, F); r = np.fft.irfft(abs(A) ** 2)[:60000]; r = r / r[0] * n / (n - np.arange(60000))
    k = 3000 + int(np.argmax(r[3000:])); far = [round(float(r[int(round(11815.4 * m)) - 15:int(round(11815.4 * m)) + 16].max()), 2) for m in (1, 2, 3, 4)]
    o = r[3000:11000].max(); P = abs(np.fft.rfft(s * np.hanning(n))) ** 2; f = np.fft.rfftfreq(n, 1/48000)
    print(f"{t} s: strongest repeat beyond 3,000 samples at {k} ({r[k]:.2f}); at 1 to 4 times 11,815.4: {far}; best between 3,000 and 11,000: {o:.2f}; share of power above 330 Hz: {P[f > 330].sum() / P[f > 5].sum():.4f}")
