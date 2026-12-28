"""FOLD's sound: where its parts begin, the 16 pulses, the cycle of the last part. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/fold-page/sound.py > analysis/fold-page/sound.txt   (numpy, scipy, ffmpeg)
Parts: the average and the spread of the wave in pieces of 10 ms. Pulses: the wave below 20 Hz; a pulse is a stretch above 0, its moment the highest point.
Last part: the same, stretches above 0.1. Its cycle also from the wave below 20 Hz compared with itself 0.3 to 3 s later (1 identical, 0 unrelated)."""
import subprocess, glob, numpy as np
from scipy.signal import butter, sosfiltfilt
R = 44100; F = glob.glob("one-offs/second-channel/*FOLD-*.webm")[0]
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", F, "-map", "0:a:0", "-f", "f32le", "-"], capture_output=True).stdout, "f4").astype(float)
lo = sosfiltfilt(butter(3, 20, fs=R, output="sos"), x)
def peaks(a, b, th):
    y = lo[int(a * R):int(b * R)]; k = np.flatnonzero(y > th); return np.array([a + (q[0] + y[q[0]:q[-1] + 1].argmax()) / R for q in np.split(k, np.flatnonzero(np.diff(k) > .1 * R) + 1)])
if __name__ == "__main__":
    n = len(x) // 441; w = x[:n * 441].reshape(n, 441); m, s = w.mean(1), w.std(1)
    print("length %.3f s; last sample above 0.001 at %.3f s; average %.4f; resting height %.3f" % (len(x) / R, np.flatnonzero(np.abs(x) > .001)[-1] / R, x.mean(), np.median(x[int(4.7 * R):int(4.9 * R)])))
    for t in ((0, .06), (.39, .47), (4.65, 4.73), (21.06, 21.12), (21.2, 21.27), (24.01, 24.08), (36.52, 36.6), (36.81, 36.87)): print("%.2f s:" % t[0], " ".join("%.2f/%.2f" % (m[i], s[i]) for i in range(round(t[0] * 100), round(t[1] * 100))))
    p = peaks(4.5, 21.3, 0); print("pulses", len(p), p.round(2)); print("gaps", np.diff(p).round(3))
    q = peaks(24.1, 36.5, .1); print("last part, high points", len(q), q.round(2)); print("gaps", np.diff(q).round(3))
    y = lo[int(24.1 * R):int(36.5 * R)][::441]; L = np.arange(30, 301); c = np.array([np.corrcoef(y[:-l], y[l:])[0, 1] for l in L]); i = np.argsort(-c)[:12]; print("last part against itself:", " ".join("%.2f s %.2f" % (L[j] / 100, c[j]) for j in i), "; at 1.11 s %.2f, 2.00 s %.2f, 2.22 s %.2f" % (c[81], c[170], c[192]))
