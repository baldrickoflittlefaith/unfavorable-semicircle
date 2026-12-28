"""The lead's own check: the odd clip against DELOCK's start. python3 -B analysis/season20-odd-clip/lead_check.py CLIP DELOCK"""
import sys, subprocess, numpy as np
R = 8000; rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
c, d = rd(sys.argv[1]), rd(sys.argv[2]); t = c[int(1.6*R):int(3.6*R)]; n = len(t); F = 2 ** int(np.ceil(np.log2(len(d) + n)))
x = np.fft.irfft(np.fft.rfft(d, F) * np.fft.rfft(t, F).conj())[:len(d) - n]; e = np.sqrt(np.convolve(d * d, np.ones(n), "valid")[:len(x)]) * np.linalg.norm(t); s = np.where(e > e.max() * .05, x / np.maximum(e, 1e-9), 0)
k = int(np.argmax(s)); o = s.copy(); o[max(0, k - R // 10):k + R // 10] = 0
print("two seconds from the middle of the clip: best place in DELOCK %.3f s, score %.3f; best anywhere else %.3f; so the clip begins at %.3f s" % (k / R, s[k], o.max(), k / R - 1.6))
