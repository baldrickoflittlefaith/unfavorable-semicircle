"""Does the 200 Hz part follow the first tones at 0:57:04 as it does at 2:12:37? Compares the two places second by second, 60 to 950 Hz.
   python analysis/harvest-sound-page/walk/fifth.py HARVEST.webm > analysis/harvest-sound-page/walk/fifth.txt      The distance, 4532.9888 s, is from plays.tsv"""
import subprocess, sys, numpy as np
R = 8820
def read(t, n):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.5f}", "-t", str(n), "-i", sys.argv[1], "-vn", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, "<f4").astype(float)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / R); X[(f < 60) | (f > 950)] = 0; return np.fft.irfft(X, len(x))
D = 7783.4503 - 3250.4615; a = read(3250.4615 + 165, 45); b = read(3250.4615 + 165 + D, 45); w = 2 * R; m = R // 50
for s in range(1, 42, 2):
    p = a[s * R:s * R + w]; c = max((np.corrcoef(p, b[s * R + k:s * R + k + w])[0, 1] for k in range(-m, m + 1)), key=abs); e = max((np.corrcoef(p[::-1], b[s * R + k:s * R + k + w])[0, 1] for k in range(-m, m + 1)), key=abs)
    t = 3415.4615 + s; print(f"second {165 + s} of the recording, 0:{int(t // 60)}:{int(t % 60):02d}: likeness {c:.2f}, backwards {e:.2f}")
