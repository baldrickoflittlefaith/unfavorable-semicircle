"""Measures the main figures of the page BRINE again, from the files held. Run from the project folder; PYTHON has numpy and scipy, ffmpeg is needed:   PYTHON -B analysis/brine-page/v2/measure.py
1. CLOCK. Is the sound a row of values at a steady rate? It is read at r values a second from 24 starting places a 24th of a value apart. At the right rate and place each reading is one byte, and bytes are spread more evenly than a wave
   between them, so the crowding of the values (kurtosis) changes with the place. At a wrong rate the place drifts and nothing changes. Number: (highest - lowest) / middle crowding over the 24 places. One minute from 0:40, left side.
2. SIDES. How much louder the hiss is on the left, over 20 s of plain hiss from 0:05, fitted both ways (right from left, left from right); errors of the copy push the two apart."""
import subprocess, glob, numpy as np
from scipy.signal import resample_poly
M = "archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/♐BRINE %d.mp4"
def load(f, a, d): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-t", str(d), "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").reshape(-1, 2).T.astype(float)
ku = lambda v: ((v - v.mean()) ** 4).mean() / v.var() ** 2
def clock(y, r): n = int(len(y) / 176400 * r) - 2; t = np.arange(n) * 176400 / r; k = [ku(np.interp(t + d / 24 * 176400 / r, np.arange(len(y)), y)) for d in range(24)]; return np.ptp(k) / np.median(k)
if __name__ == "__main__":
    print("video | clock at 5,000 | 4,999 | 5,001 | 4,937 | 5,065 | hiss left/right, WebM, both ways | MP4, both ways")
    for n in range(16):
        w = glob.glob(f"brine/BRINE {n}-*.webm")[0]; y = resample_poly(load(w, 40, 60)[0], 4, 1); o = [clock(y, r) for r in (5000, 4999, 5001, 4937, 5065)]
        g = []
        for f in (w, M % n): L, Q = load(f, 5, 20); g.append(f"{L @ Q / (Q @ Q):.4f} to {L @ L / (L @ Q):.4f}")
        print(f"BRINE {n:2d} | " + " | ".join(f"{v:.3f}" for v in o) + " | " + " | ".join(g), flush=True)
