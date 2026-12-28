"""fend_a.py: what is measurable of FEND's faint soundtrack (FEND 0 and eight others).
   nice python3 -B analysis/text-pages/fend_a.py > analysis/text-pages/fend_a.txt     (from the project folder; numpy and ffmpeg)"""
import glob, subprocess, hashlib, numpy as np
V = "archive-org/unfavorablesemicircle_201912/youtube2/"
def dec(n, fmt="f32le"):
    f = glob.glob(glob.escape(V) + "*FEND %d-*" % n)[0]
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-f", fmt, "-"], capture_output=True).stdout, "<f4" if fmt == "f32le" else "<i2")
x = dec(0); i = np.flatnonzero(x); e = i[-1] + 1; print("samples %d; not zero from %d to %d = %.4f s; share of zeros inside %.4f" % (len(x), i[0], i[-1], e / 44100, (x[:e] == 0).mean()))
y = x[:e].astype(float); u = 1 / 32768
print("highest %.3g, lowest %.3g, = %.2f and %.2f steps of 16-bit sound; typical (rms) %.3g = %.2f steps = %.1f dB; average %.3g" % (y.max(), y.min(), y.max() / u, y.min() / u, y.std(), y.std() / u, 20 * np.log10(y.std()), y.mean()))
s = dec(0, "s16le"); print("saved as 16-bit: values used", np.unique(s, return_counts=True))
print("rms in steps, every 0.1 s:", [round(float(np.std(y[k:k + 4410]) / u), 2) for k in range(0, e, 4410)])
P = np.abs(np.fft.rfft(y * np.hanning(e))) ** 2; f = np.fft.rfftfreq(e, 1 / 44100); print("share of energy by pitch, Hz:", {"%d-%d" % (a, b): round(float(P[(f >= a) & (f < b)].sum() / P.sum()), 3) for a, b in ((0, 50), (50, 500), (500, 2000), (2000, 5000), (5000, 10000), (10000, 16000), (16000, 22051))})
def best(a, b): c = np.fft.irfft(np.fft.rfft(a, 2 * len(a)) * np.conj(np.fft.rfft(b, 2 * len(a)))); c /= np.sqrt((a @ a) * (b @ b)); return c
c = best(y, y); k = np.arange(len(c)); c[:200] = 0; c[-e:] = 0; m = int(c.argmax()); print("likeness with itself moved on: best %.3f at %.1f ms" % (c[m], m / 44.1))
# mirrors: pieces of 1,024 samples played backwards, against the sound around them (nearest 0.4 s)
R = []
for a in range(0, e - 1024, 512):
    p = y[a:a + 1024][::-1]; p = p - p.mean(); lo = max(0, a - 17640); z = y[lo:min(e, a + 18664)]; q = np.lib.stride_tricks.sliding_window_view(z, 1024); r = (q - q.mean(1, keepdims=True)) @ p / (np.std(q, 1) * p.std() * 1024 + 1e-30); j = int(np.abs(r).argmax()); R.append((abs(r[j]), a, lo + j))
v = np.array(R); print("pieces of 1,024 samples backwards against the 0.4 s around them: middle %.3f, best %.3f" % (np.median(v[:, 0]), v[:, 0].max()), "| best five (likeness, piece at sample, found at):", [(round(q[0], 2), q[1], q[2]) for q in sorted(R)[::-1][:5]])
r = np.random.default_rng(0); z = np.fft.irfft(np.abs(np.fft.rfft(y)) * np.exp(2j * np.pi * r.random(e // 2 + 1)), e); Q = []
for a in range(0, e - 1024, 512):
    p = z[a:a + 1024][::-1]; p = p - p.mean(); lo = max(0, a - 17640); w = z[lo:min(e, a + 18664)]; q = np.lib.stride_tricks.sliding_window_view(w, 1024); Q.append(np.abs((q - q.mean(1, keepdims=True)) @ p / (np.std(q, 1) * p.std() * 1024 + 1e-30)).max())
print("the same for noise made here with the same pitches: middle %.3f, best %.3f" % (np.median(Q), max(Q)))
print("sound B and C, first and last value beyond 1/100:", [(n, *(np.flatnonzero(np.abs(dec(n)) > .01)[[0, -1]] / 44100).round(3)) for n in (2, 12)])
