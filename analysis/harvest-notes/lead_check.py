"""The lead's own check: one copy of the 29-second section (at 0:56:36, not an average) slid along all of HARVEST, 60 to 450 Hz, whitened by band. python3 -B lead_check.py HARVEST.webm"""
import sys, subprocess, numpy as np
sr = 1000; raw = subprocess.run(["nice", "ffmpeg", "-v", "error", "-i", sys.argv[1], "-map", "0:a:0", "-af", "highpass=f=60,highpass=f=60,lowpass=f=450", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
x = np.frombuffer(raw, np.float32).astype(np.float32); print("length %.0f s" % (len(x) / sr)); n = 29 * sr; F = 2 ** int(np.ceil(np.log2(len(x) + n)))
cs = np.r_[0, np.cumsum(x.astype(float) ** 2)]; e = np.sqrt(cs[n:] - cs[:-n]) + 1e-6; X = np.fft.rfft(x, F)
quiet = e < .02 * np.median(e)   # silence would divide by almost nothing
def run(t): c = np.fft.irfft(X * np.fft.rfft(t, F).conj(), F)[:len(e)]; s = c / e / np.linalg.norm(t); s[quiet] = 0; return s
t0 = (56 * 60 + 36) * sr; t = x[t0:t0+n]
for name, tt in (("the section", t), ("the same, backwards", t[::-1].copy())):
    s = run(tt); out = []
    for _ in range(11): k = int(s.argmax()); out.append((k / sr, s[k])); s[max(0, k - n):k + n] = -1
    print(name + ":", "; ".join(f"{int(a//3600)}:{int(a%3600//60):02d}:{a%60:04.1f} {v:.2f}" for a, v in out))
