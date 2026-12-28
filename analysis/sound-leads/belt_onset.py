"""Question 1, third step: since when is 15 in 19, and is it absent before?   PY -B belt_onset.py > belt_onset.txt"""
import subprocess, numpy as np
from pathlib import Path
from scipy.signal import butter, sosfiltfilt
P = Path(__file__).resolve().parents[2]; S = 44100
def dec(n): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(P / f"stabilitory-newing-BELT/⊕BELT {n}.mp4"), "-map", "0:a:0", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout, "<f4").reshape(-1, 2).T.astype("f8")
X, Y, Z = dec(19), dec(15), dec(2); o = -1658485; n = X.shape[1]; q = butter(4, (5000, 15000), "band", fs=S, output="sos"); f = lambda a: sosfiltfilt(q, a, axis=1)
def row(u, v): return (u * v).sum() / np.sqrt((u ** 2).sum() * (v ** 2).sum() + 1e-12), (u * v).sum() / ((v ** 2).sum() + 1e-12)
a = int(357 * S); x, y = f(X[:, a:int(361 * S)]), f(Y[:, a + o:int(361 * S) + o]); w = S // 10; print("fine, 5-15 kHz, 0.1 s: time in 19, time in 15, likeness, gain, loudness of 15 in the band")
for i in range(int(1.3 * S), int(2.6 * S), w): print("  %.2f %.2f  %6.3f %6.3f  %.5f" % ((a + i) / S, (a + i + o) / S, *row(x[:, i:i + w], y[:, i:i + w]), y[:, i:i + w].std()))
e = Y.reshape(2, -1)[:, :Y.shape[1] // w * w].reshape(2, -1, w).std(2).max(0); g = e > .001; j = np.flatnonzero(np.diff(g.astype(int))); print("15: sound begins or ends, 310-335 s:", [("begins" if g[k + 1] else "ends", round((k + 1) / 10, 1)) for k in j if 3100 < k < 3350])
print("before: windows of 0.5 s in which 15 has sound; expected loudness if 15 were there at 0.06, against loudness of 19")
h = S // 2; bad = tot = 0; gs = []
for t in range(int(38 * S), int(358.5 * S), h):
    u, v = X[:, t:t + h], Y[:, t + o:t + o + h]
    if v.std() < .01: continue
    tot += 1; gs.append(row(u, v)[1]); bad += u.std() < .5 * .06 * v.std()
print("  %d windows; in %d of them 19 is quieter than half of what 15 at 0.06 would give; middle gain %.4f, spread %.4f" % (tot, bad, np.median(gs), np.std(gs)))
j = 14677000
for s in range(0, 37, 4): print("2 on 15, %2d s after its start: likeness %.3f, gain %.3f" % (s, *row(Z[:, s * S:(s + 1) * S], Y[:, j + s * S:j + (s + 1) * S])))
r = X[:, int(355 * S):]; b = Y[:, int(355 * S) + o:n + o]; out = np.c_[r * 5, np.zeros((2, S // 2)), b * 3]; out *= .8 / np.abs(out).max()
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-", "-b:a", "192k", str(P / "analysis/sound-leads/belt19-end-then-belt15-same-place.mp3")], input=out.T.astype("<f4").tobytes())
