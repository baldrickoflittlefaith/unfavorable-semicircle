"""Lead's check of the two weak joins, from the listening clips only: which of the 100 pieces fits just before piece 82 (BRINE 2) and before 64 (BRINE 3)? The later piece is found by sliding; the earlier one must start one step (2.302 s) before it, give or take 90 ms, because the piece files do not all begin at their cut (seen on certain joins: 2.263 to 2.381 s). A first version allowed 10 ms, missed the place and put piece 18 twelfth and 56 twenty-second. All 100 pieces have the same freedom."""
import subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, correlate
R = 44100
def load(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
P = {k: load(f"analysis/depth/sounds/{k:03d}.flac") for k in range(1, 101)}
for clip, late, early in (("BRINE-2-at-1m44s", 82, 18), ("BRINE-3-at-2m10s", 64, 56)):
    c = load(f"analysis/depth-brine-mp4/clips/{clip}.mp3")
    for name, lo in (("with the hum", 40), ("without the hum, over 250 Hz", 250)):
        f = lambda x: sosfiltfilt(butter(4, [lo, 1700], "band", fs=R, output="sos"), x); y = f(c); s = f(P[late])[4410:90000]; q = correlate(y, s, "valid", "fft") if len(y) >= len(s) else None
        at = (int(np.argmax(q)) - 4410) if q is not None else None
        if at is None: print("clip too short"); continue
        def score(x):  # the piece starts 2.302 s before `at`; only what lies in the clip after its first 0.27 s and before the cut counts
            b = -9
            for d in range(-3969, 3970, 3):
                o = at - 101529 + d; i = max(0, int(.27 * R) - o); j = min(int(2.25 * R), len(y) - o)
                if j - i < 4000: continue
                u, v = x[i:j], y[o + i:o + j]; b = max(b, float(u @ v / np.sqrt((u @ u) * (v @ v))))
            return b, (j - i) / R
        r = sorted(((score(f(P[k])), k) for k in P), reverse=True); z = max(score(f(P[k][::-1]))[0] for k in P)
        n = [k for _, k in r].index(early) + 1; print(f"{clip}: piece {late} starts at {at / R:.2f} s | before it, {name}: piece {early} is number {n} of 100 with {[a for (a, _), k in r if k == early][0]:.3f} over {r[0][0][1]:.2f} s; next {[(k, round(a, 3)) for (a, _), k in r if k != early][:2]}; backwards {z:.3f}")
