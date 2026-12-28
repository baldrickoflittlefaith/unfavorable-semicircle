"""align.py WORK : moves the MP4's sound (m.f32) onto the WebM's time (w.f32) and writes m2.npy (moved, equal gain), v.npy (mean of both), w.npy. Both sides. Delay by cross-spectrum, every 10 s, to 1/100 sample."""
import sys, numpy as np
S = sys.argv[1] + "/"; w = np.fromfile(S + "w.f32", "<f4").reshape(-1, 2); m = np.fromfile(S + "m.f32", "<f4").reshape(-1, 2); sr = 44100; D = 1599; print("values", len(w), len(m))
m = np.concatenate([m[D:], np.zeros((D, 2), "f4")])[:len(w)] if len(m) - D < len(w) else m[D:D + len(w)]
if len(m) < len(w): m = np.concatenate([m, np.zeros((len(w) - len(m), 2), "f4")])
n = 10 * sr; f = np.fft.rfftfreq(n, 1 / sr); b = (f > 100) & (f < 4000); d = np.linspace(-2, 2, 401); out = []
for c in (0, 1):
    for s in range(0, len(w) - n, n):
        X = np.fft.rfft(w[s:s + n, c]); Y = np.fft.rfft(m[s:s + n, c]); C = Y[b] * X[b].conj(); q = [(C * np.exp(2j * np.pi * f[b] * e / sr)).sum().real for e in d]; k = int(np.argmax(q)); p = np.sqrt((abs(X[b]) ** 2).sum() * (abs(Y[b]) ** 2).sum()); out.append((c, s / sr, d[k], q[k] / p, q[k] / (abs(Y[b]) ** 2).sum()))
o = np.array(out)
for c in (0, 1):
    z = o[o[:, 0] == c]; good = z[z[:, 3] > .8]; print("side", "LR"[c], "delay left over (samples): middle %.2f, 5 to 95 %% %.2f to %.2f; gain middle %.4f, %.4f to %.4f; likeness 100-4,000 Hz: middle %.4f, lowest %.4f" % (np.median(good[:, 2]), *np.percentile(good[:, 2], [5, 95]), np.median(good[:, 4]), *np.percentile(good[:, 4], [5, 95]), np.median(z[:, 3]), z[:, 3].min()))
e = float(np.median(o[o[:, 3] > .8][:, 2])); g = float(np.median(o[o[:, 3] > .8][:, 4])); N = len(m); F = np.fft.rfftfreq(N)
m2 = np.stack([np.fft.irfft(np.fft.rfft(m[:, c].astype(float)) * np.exp(2j * np.pi * F * e), N) * g for c in (0, 1)], 1).astype("f4")
np.save(S + "w.npy", w); np.save(S + "m2.npy", m2); np.save(S + "v.npy", (w + m2) / 2); print("moved by 1599 %+.2f samples, gain %.4f" % (e, g))
