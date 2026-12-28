"""same_sound.py FILE1 FILE2 SECOND... : distance and likeness of two sounds, 5 s at each place, each channel"""
import subprocess, sys, numpy as np
def read(f, t, c): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "atrim=%f:%f,pan=mono|c0=c%d" % (t, t + 5, c), "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
for t in map(float, sys.argv[3:]):
    for c in (0, 1):
        a, b = read(sys.argv[1], t, c), read(sys.argv[2], t, c); n = min(len(a), len(b)); a, b = a[:n] - a[:n].mean(), b[:n] - b[:n].mean(); q = np.fft.irfft(np.fft.rfft(b, 2 * n) * np.conj(np.fft.rfft(a, 2 * n))); k = np.arange(-5000, 5001); j = q[k].argmax(); print("%.0f s, channel %d: second later by %d samples (%.4f s), likeness %.4f" % (t, c, k[j], k[j] / 44100, q[k][j] / np.sqrt((a @ a) * (b @ b))))
