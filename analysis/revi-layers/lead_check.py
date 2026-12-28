"""Second check: in the one-channel file and the stereo copy, laid on each other by their best delay, the mean height of the one channel for each pair of sides (left up or down, right up or down). A sum predicts +, 0, 0, -.   python lead_check.py ONE.mp4 STEREO.mp4"""
import sys, subprocess, numpy as np
from scipy.signal import correlate
def rd(f, n): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, n)
m = rd(sys.argv[1], 1)[:, 0]; s = rd(sys.argv[2], 2); k = min(len(m), len(s)); c = correlate(s[:k].sum(1), m[:k], method="fft"); d = int(np.argmax(c)) - (k - 1); print("delay", d, "samples")
for name, d in (("in place", d), ("1,000 samples wrong", d + 1000)):
    a = max(0, -d); n = min(len(m) - a, len(s) - a - d); x = m[a:a + n]; L, R = s[a + d:a + d + n].T; print(name)
    for l in (1, -1):
        for r in (1, -1):
            q = x[(l * L > .5) & (r * R > .5)]; print("  left", "up  " if l > 0 else "down", "right", "up  " if r > 0 else "down", f"| {len(q):7d} samples | mean height {q.mean():+.3f} | middle half {np.percentile(q, 25):+.2f} to {np.percentile(q, 75):+.2f}")
