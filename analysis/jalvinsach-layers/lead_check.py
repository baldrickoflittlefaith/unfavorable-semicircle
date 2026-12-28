"""Second check, written apart from the other scripts, of two claims on JALVINSACH's sound: the wave rests at three heights, and two playings of sound A never stand at opposite full heights.
   python lead_check.py one-offs/second-channel/JALVINSACH-*.webm"""
import sys, subprocess, numpy as np
from scipy.signal import fftconvolve
SR = 48000; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-map", "0:a:0", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout, "<i2")
s = lambda t, n: x[int(t * SR):int((t + n) * SR)].astype("f4")
for t, w in ((600, "A and B together"), (3600, "B alone")):
    h = np.histogram(np.abs(s(t, 60)), bins=np.arange(0, 33001, 3000))[0]; print(w, "from", t, "s, share by height in steps of 3,000:", (h / h.sum()).round(2))
a = s(600, 20); y = s(600 + 3500, 220); c = fftconvolve(y - y.mean(), (a - a.mean())[::-1], "valid"); i = int(np.argmax(c)); D = 3500 * SR + i; print("the second playing begins", D, "samples =", round(D / SR, 4), "s after the first;  ticks of 1/933.5705 s:", round(D / SR * 933.5705401, 2))
for off, w in ((0, "in place"), (51400, "1,000 ticks wrong"), (-51400, "1,000 ticks wrong, other way")):
    p = x[600 * SR:2400 * SR].astype("f4"); q = x[600 * SR + D + off:2400 * SR + D + off].astype("f4"); full = (np.abs(p) > 26000) & (np.abs(q) > 26000); print(f"{w}: likeness {np.corrcoef(p, q)[0, 1]:.3f}; both at full height at {full.sum()} samples, of opposite sign {100 * (p[full] * q[full] < 0).mean():.2f}%")
