"""Second check, written apart from the other scripts. A piece of 20 s is cut out at time T and laid on the same soundtrack around T + D, at 44,100 a second, by plain correlation (scipy). Prints the best place in a window of 4 s, its likeness, and the best place in another part, for comparison.
    python lead_loops.py NAME VIDEO D T1 T2 ..."""
import sys, subprocess, numpy as np
from scipy.signal import fftconvolve
name, video, D = sys.argv[1], sys.argv[2], float(sys.argv[3]); R = 44100
def cut(t, n):
    b = subprocess.run(["nice", "ffmpeg", "-v", "error", "-nostdin", "-ss", "%.6f" % max(0, t - 5), "-i", video, "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-af", "atrim=start=%.6f:duration=%.6f" % (min(t, 5), n), "-f", "f32le", "-"], capture_output=True).stdout; return np.frombuffer(b, "<f4").astype(float)
def best(p, x):
    p = p - p.mean(); n = len(p); c = fftconvolve(x, p[::-1], "valid"); s = np.concatenate([[0], np.cumsum(x)]); q = np.concatenate([[0], np.cumsum(x * x)]); v = q[n:] - q[:-n] - (s[n:] - s[:-n]) ** 2 / n; r = c / np.sqrt(np.maximum(v, 1e-12) * (p @ p)); i = int(np.argmax(r)); return i, r[i]
for T in map(float, sys.argv[4:]):
    p = cut(T, 20); i, r = best(p, cut(T + D - 2, 24)); j, o = best(p, cut(T + D + 97, 24)); print("%-9s piece at %7.0f s: returns %.5f s later, likeness %.3f | 99 s further on %.3f" % (name, T, D - 2 + i / R, r, o))
