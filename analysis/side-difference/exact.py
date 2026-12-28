"""BRINE 0 from tomasf's WAV: the hiss is the same on both sides, 1.6818 times louder on the left, so right - left/1.6818 is the hidden recording alone.
python3 -B analysis/side-difference/exact.py FILE.wav OUT.wav > analysis/side-difference/exact.txt"""
import sys, wave, numpy as np
w = wave.open(sys.argv[1]); r = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, 2).astype(float); L, Q = x.T; B = r // 20
g = np.array([L[i:i+r] @ Q[i:i+r] / max(Q[i:i+r] @ Q[i:i+r], 1) for i in range(0, len(L) - r, r)]); print("left/right, second by second: median %.4f, %d of %d within 0.001 of it" % (np.median(g), (abs(g - np.median(g)) < .001).sum(), len(g)))
d = Q - L / np.median(g); k = len(d) // B; e = np.sqrt((d[:k*B].reshape(k, B) ** 2).mean(1)); on = np.flatnonzero(e > 300); seg = np.split(on, np.flatnonzero(np.diff(on) > 30) + 1); base = np.median(e); out = []
for s in seg:
    print("recording from %.2f to %.2f s, %.0f dB above what is left of the hiss" % (s[0] / 20, (s[-1] + 1) / 20, 20 * np.log10(np.sqrt((e[s] ** 2).mean()) / base)))
    if len(s) > 10: out += [d[max(0, s[0] * B - r // 5):(s[-1] + 1) * B + r // 5], np.zeros(r // 2)]
out = np.concatenate(out); o = wave.open(sys.argv[2], "wb"); o.setparams((1, 2, r, 0, "NONE", "")); o.writeframes((out / abs(out).max() * 29000).astype("<i2").tobytes())
