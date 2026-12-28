"""Question 3, step 5: SQEN from 35.0 to 39.6 s split into a fast and a slow sound.   PY -B layers_slow.py WORK > layers_slow.txt"""
import sys, subprocess, numpy as np
from pathlib import Path
from scipy.signal import butter, sosfiltfilt
from layers import dec, flat, SC, S, H
W = Path(sys.argv[1]); a, b = 35.0, 39.6; x = dec(SC / "SQEN.mp4")[int(a * S):int(b * S), 0]; ST = [(1, 1), (1, -1), (-1, 1), (-1, -1)]; lev = np.array([.475 * (p + q) for p, q in ST]); C = np.array([[1.5 * (p != r) + 150. * (q != s) for r, s in ST] for p, q in ST]); E = np.minimum(np.abs(x[:, None] - lev), .6); c = E[0].copy(); back = np.zeros((len(x), 4), "i1")
for i in range(1, len(x)): m = c[:, None] + C; k = m.argmin(0); back[i] = k; c = m[k, range(4)] + E[i]
s = int(c.argmin()); o = np.empty(len(x), int)
for i in range(len(x) - 1, -1, -1): o[i] = s; s = back[i, s]
A, B = np.array([p for p, _ in ST])[o], np.array([q for _, q in ST])[o]; f = flat(x); j = np.flatnonzero(np.diff(B)); print("changes of the fast sound %d, of the slow one %d, at %s s" % ((np.diff(A) != 0).sum(), len(j), (a + j / S).round(3).tolist())); print("rests farther than 0.12 from the sum of both: %.2f%% of %d; with the fast sound moved by 1,000 samples %.1f%%, with the slow one moved by 0.25 s %.1f%%" % (100 * (np.abs(x - lev[o])[f] > .12).mean(), f.sum(), 100 * (np.abs(x - .475 * (np.roll(A, 1000) + B))[f] > .12).mean(), 100 * (np.abs(x - .475 * (A + np.roll(B, S // 4)))[f] > .12).mean()))
hp = butter(2, 20, "high", fs=S, output="sos"); g = lambda z: .3 * sosfiltfilt(hp, z.astype(float)); z = np.zeros(S // 2); (W / "o.f32").write_bytes(np.r_[g(x), z, g(.475 * A), z, g(.475 * B)].astype("<f4").tobytes()); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", str(W / "o.f32"), "-b:a", "128k", str(H / "sqen-0m35-as-it-is-then-fast-sound-then-slow-sound.mp3")], stdin=subprocess.DEVNULL)
