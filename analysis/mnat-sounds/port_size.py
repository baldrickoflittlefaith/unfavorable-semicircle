"""PORT's inverted echo: in one channel, its size, and NODE. Usage: python -B port_size.py > port_size.txt"""
import numpy as np, echo_lib as e
from scipy.signal import butter, sosfiltfilt
R = 16000; L, Q = e.snd("PORT", 0, 715.35, "c0"), e.snd("PORT", 0, 715.35, "c1")
def smooth(x):
    N = 1 << 17; h = N // 2; P = 0
    for i in range(0, len(x) - h, h // 2): P = P + np.abs(np.fft.rfft(x[i:i + h] * np.hanning(h), N)) ** 2
    q = np.fft.rfftfreq(N, 1 / R); w = int(30 / q[1]); E = np.convolve(P, np.ones(w) / w, "same"); c = np.fft.irfft(np.where((q > 300) & (q < 6000), P / (E + 1e-12), 0)); z = c[80:4000] / c[80:4000].std(); i = int(z.argmin()); j = np.abs(np.arange(80, 4000) / 16 - 68.75) <= .15; return f"lowest {z[i]:.1f} at {(i + 80) / 16:.2f} ms, near 68.75: {z[j].min():.1f} (rank {100 * (z < z[j].min()).mean():.2f}%)"
for n, x in (("left", L), ("right", Q), ("sum", L + Q), ("difference", L - Q)): h = len(x) // 2; print(f"{n:10s} whole {smooth(x)} | halves {smooth(x[:h])} | {smooth(x[h:])}")
so = butter(4, [300, 6000], "band", fs=R, output="sos"); a, b = sosfiltfilt(so, L), sosfiltfilt(so, Q); k = 1100
c = lambda u, v: float((u * v).sum() / np.sqrt((u * u).sum() * (v * v).sum()))
print("plain likeness over 300 Hz: left with right 68.75 ms earlier %+.3f, right with left earlier %+.3f, no delay %+.3f" % (c(a[k:], b[:-k]), c(b[k:], a[:-k]), c(a, b))); o = [c(a[j:], b[:-j]) for j in range(500, 2000, 37)]; print("   at 41 other delays: from %+.3f to %+.3f" % (min(o), max(o))); print("   most that undoing it can remove: %.3f dB" % (10 * np.log10(1 - c(a[k:], b[:-k]) ** 2)))
def phat(a, b):
    N = 1 << 17; h = min(N // 2, len(a)); acc = 0; q = np.fft.rfftfreq(N, 1 / R); m = (q > 300) & (q < 6000)
    for i in range(0, len(a) - h + 1, h // 2): A, B = (np.fft.rfft(v[i:i + h] * np.hanning(h), N) for v in (a, b)); C = A * np.conj(B); acc = acc + np.where(m, C / (np.abs(C) + 1e-12), 0)
    return np.fft.irfft(acc)
for n, f, s, t in (("RUN 48 to 94 s", "RUN", 48.5, 46),):          # NODE and COEF were tried: their sound has one channel, so this test cannot be made
    if 1:
        c1, c2 = e.snd(f, s, t, "c0"), e.snd(f, s, t, "c1"); g = phat(c1, c2); k = np.arange(80, 8000); o = []
        for sg in (1, -1): z = g[sg * k]; z = z / z.std(); i = int(z.argmin()); o.append(f"{'+' if sg > 0 else '-'}{k[i] / 16:.2f} ms {z[i]:.1f}")
        print(f"{n}: channels alike {c(c1, c2):.4f}; lowest", " | ".join(o))
