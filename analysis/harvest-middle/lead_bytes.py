"""Do the 8 values in each 1/625 s behave like the 8 bytes of one step of a 32-bit stereo sound file?   python lead_bytes.py HARVEST_VIDEO
352,800 bytes a second (44,100 x 2 channels x 4 bytes) played at 5,000 a second is exactly 70.56 times slower.
For each of the 8 places: its average, its spread that repeats, and how it goes with the place 4 further on (the other channel)."""
import subprocess, sys, numpy as np
np.set_printoptions(precision=3, suppress=True, linewidth=170); print("44100 x 8 / 5000 =", 44100 * 8 / 5000)
def take(t, d=60):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", sys.argv[1], "-t", str(d), "-map", "0:a:0", "-ac", "1", "-ar", "50000", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float); return x[:len(x) // 80 * 80]
for t in (1800, 5400, 9000, 14000, 18000, 23000, 28000, 32000):
    x = take(t); m = x.reshape(-1, 80).mean(0); s = x.std(); start = int(np.argmin(m[:80])) % 10
    v = x.reshape(-1, 10)[:, start].reshape(-1, 8); lag = lambda a, b, k: np.corrcoef(v[:len(v) - k, a], v[k:, b])[0, 1]
    print(t, "s: average wave over 1/625 s, at its 8 values, in spreads:", (m[start::10] / s).round(3)); print("      same place, one step later:", np.array([lag(a, a, 1) for a in range(8)]), "| with the place 4 further on, same step:", np.array([lag(a, (a + 4) % 8, 0 if a < 4 else 1) for a in range(8)]))
