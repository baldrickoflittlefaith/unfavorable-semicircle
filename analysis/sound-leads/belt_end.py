"""Question 1, second step: the last 20 s of BELT 19 on BELT 15, by band.   PY -B belt_end.py > belt_end.txt"""
import subprocess, numpy as np
from pathlib import Path
from scipy.signal import correlate, butter, sosfiltfilt
P = Path(__file__).resolve().parents[2]; S = 44100
def dec(n): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(P / f"stabilitory-newing-BELT/⊕BELT {n}.mp4"), "-map", "0:a:0", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout, "<f4").reshape(-1, 2).T.astype("f8")
X, Y = dec(19), dec(15); n = X.shape[1]; o = round((332.810 + .0552 + .002) * S) - n
p = X[:, -2 * S:]; g = 1000; a = n - 2 * S + o; c = sum(correlate(Y[k, a - g:a + 2 * S + g], p[k], "valid", "fft") for k in (0, 1)); d = int(c.argmax()) - g; o += d; print("19 ends at %.5f s of 15; samples of 19 %d; offset %d; peak to edge of the search %.1f" % ((n + o) / S, n, o, c.max() / np.abs(c).mean()))
print("level of the end (last 2 s) left, right: 19 %s, 15 %s" % (X[:, -2 * S:].std(1).round(3), Y[:, a + d:a + d + 2 * S].std(1).round(3)))
T = 20 * S; bands = ((60, 300), (300, 1000), (1000, 4000), (5000, 15000)); w = S // 2
for wrong in (0, S):
    print("place", "required" if not wrong else "wrong by 1 s", "| for each band: likeness, gain of 15 in 19 | loudness of 19 and 15"); R = []
    for lo, hi in bands:
        q = butter(4, (lo, hi), "band", fs=S, output="sos"); s = n - T - S; x = sosfiltfilt(q, X[:, s:], axis=1)[:, S:]; y = sosfiltfilt(q, Y[:, s + o - wrong:n + o - wrong], axis=1)[:, S:]; R.append((x, y))
    for i in range(0, T - w + 1, w):
        r = []
        for x, y in R: u, v = x[:, i:i + w], y[:, i:i + w]; r.append("%6.3f %6.3f" % ((u * v).sum() / np.sqrt((u ** 2).sum() * (v ** 2).sum() + 1e-12), (u * v).sum() / ((v ** 2).sum() + 1e-12)))
        t = n - T + i; print("  %7.2f s | %s | %.3f %.3f" % (t / S, " | ".join(r), X[:, t:t + w].std(), Y[:, t + o - wrong:t + o - wrong + w].std()))
