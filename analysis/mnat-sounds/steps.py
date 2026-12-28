"""Claim C, second part: steps ("ticks") and rounded delays in RUN, the figure -4.16 dB, whitened PORT and NODE, held notes. Usage: python -B steps.py > steps.txt"""
import numpy as np, echo_lib as e
from scipy.signal import fftconvolve, find_peaks
S = 44100; U = .37588
print("C5. Part | strongest beat of the jumps, 300 to 7,000 Hz (times above the middle) | next, not a multiple | mnat's rate | delay measured | his rule with our rate | with his rate")
his = [("01", 11, 12, 439.85), ("02", 28.7, 2.4, 471.65), ("06", 44.5, 3, 381.23), ("07", 50, 40, 1202.89), ("08", 96, 11.5, 4447.62), ("09", 109.3, 5.8, 1059.95), ("10", 117, 10, 5633.86), ("11", 130, 11, 2571.19), ("12", 143.6, 1.7, 6612.71), ("--", 32.5, 3.5, None), ("--", 37.6, 2.8, None)]
for name, s, t, h in his:
    x = e.snd("RUN", s, t, "mono", S); y = np.diff(x) ** 2; y = np.minimum(y, np.quantile(y, .995)); y -= y.mean(); n = 1 << int(np.ceil(np.log2(len(y) * 4))); F = np.abs(np.fft.rfft(y * np.hanning(len(y)), n)); q = np.fft.rfftfreq(n, 1 / S)
    a, z = np.searchsorted(q, [300, 7000]); k = a + int(F[a:z].argmax()); med = np.median(F[a:z]); f = q[k]; r = q[a:z] / f; ok = (np.abs(r * 6 - np.round(r * 6)) > .02); nx = F[a:z][ok].max() / med
    c, L = e.curve(x, S, .5); i0 = int(.3745 * S); i1 = int(.3785 * S); i = i0 + int(c[i0:i1].argmin()); l, m, g = c[i - 1:i + 2]; d = (i + .5 * (l - g) / (l - 2 * m + g)) / S
    rule = lambda f: np.ceil(U * f) / f * 1000
    print(f"   {name} {s:6.1f}-{s + t:6.1f} s | {f:8.2f} Hz ({F[k] / med:.0f}) | {nx:.0f} | {h} | {d * 1000:.3f} ms, {L[i]:+.2f} dB | {rule(f):.3f} | {rule(h) if h else float('nan'):.3f}", f"| beat at his rate {F[np.searchsorted(q, h * .9995):np.searchsorted(q, h * 1.0005) + 1].max() / med:.0f}" if h else "")
print("\nC6. Level of the sum at 377.403 ms around 12.000 s")
for how in ("mono", "c0", "c1"):
    x = e.snd("RUN", 10, 14, how, S); k = round(.377403 * S); o = []
    for w in (.05, .1, .25, .5, 1, 2, 4):
        i = int(2 * S); a = x[i:i + int(w * S)]; b = x[i - k:i - k + len(a)]; o.append(f"{w}: {10 * np.log10(((a + b) ** 2).mean() / (a ** 2).mean()):+.2f}")
    print("  ", how, " ".join(o), "dB; at 375.88 ms, 2 s:", f"{10 * np.log10(((x[2 * S:4 * S] + x[2 * S - round(U * S):4 * S - round(U * S)]) ** 2).mean() / (x[2 * S:4 * S] ** 2).mean()):+.2f}", "| by frequency, 2 s:", end=" ")
    a = np.abs(np.fft.rfft((x[2 * S:4 * S] + x[2 * S - k:4 * S - k]) * np.hanning(2 * S))) ** 2; b = np.abs(np.fft.rfft(x[2 * S:4 * S] * np.hanning(2 * S))) ** 2; q = np.fft.rfftfreq(2 * S, 1 / S); print(" ".join(f"{l}-{h}: {10 * np.log10(a[(q >= l) & (q < h)].sum() / b[(q >= l) & (q < h)].sum()):+.1f}" for l, h in ((20, 200), (200, 500), (500, 1500), (1500, 6000))))
print("\nC7. Whitened: lowest value from 5 ms to 1 s, in spreads; the same place in each half; the value at 68.84 ms")
def white(x, R=16000):
    n = len(x); X = np.fft.rfft(x, 2 * n); P = np.abs(X); w = max(3, int(30 / (R / 2 / n))); E = np.convolve(P, np.ones(w) / w, "same") + 1e-9; q = np.fft.rfftfreq(2 * n, 1 / R); Y = np.where((q > 100) & (q < 6000), X / E, 0); a = np.fft.irfft(np.abs(Y) ** 2); a = a[:R] / a[0]; return a
def low(x): a = white(x); z = min(16000, len(x) // 2); s = a[80:z].std(); k = 80 + int(a[80:z].argmin()); return k, a[k] / s, a / s
def line(n, x):
    k, v, a = low(x); h = len(x) // 2; p, q = low(x[:h]), low(x[h:]); near = lambda t: t[2][k - 2:k + 3].min() if k + 3 < h // 2 else float("nan"); j = int(.06884 * 16000)
    print(f"   {n:34s} lowest {v:+.1f} at {k / 16:.2f} ms | halves there {near(p):+.1f} {near(q):+.1f} | 68.84 ms: {a[j - 3:j + 4].min():+.1f} | highest {a[80:16000].max():+.1f}")
for how in ("mono", "c0", "c1"):
    for s, t in ((0, 1.5), (0, 5), (0, 20), (20, 60), (4409, 5.5)): line(f"PORT {how} {s} s, {t} s", e.snd("PORT", s, t, how))
x = e.snd("PORT", 0, 20); y = x.copy(); k = round(.06884 * 16000); y[k:] -= .3 * x[:-k]; line("PORT 0-20 s, echo planted by us", y)
for n, s, t in (("squeal 8:04", 483.8, 3), ("squeal 20:40", 1240.4, 3), ("high noise", 1407.77, .92), ("crunching", 3529, 33), ("melody", 8219.4, 11.2)): line("NODE " + n, e.snd("NODE", s, t))
line("RUN 10-24 s", e.snd("RUN", 10.2, 13.5)); line("RUN 48-94 s", e.snd("RUN", 48.5, 46))
print("\nC3. Held notes, 48.7 to 145 s: the twelve strongest peaks of 150 to 1,500 Hz over the median, mean of 24 chords, dB")
R = 16000; x = e.snd("RUN", 46, 99.4); parts = [(48.6, 95.3, .376592), (95.4, 108.5, .375931), (108.5, 115.9, .376431), (115.9, 128.7, .375941), (128.7, 143.4, .376091), (143.4, 146, .375943)]
def delay(x, d): i = np.arange(len(x)) - d * R; return np.interp(i, np.arange(len(x)), x)
def notes(y):
    o = []
    for c in range(23):
        a = int((48.75 + 4.03 * c + .4 - 46) * R); w = y[a:a + int(3.4 * R)]; P = 10 * np.log10(np.abs(np.fft.rfft(w * np.hanning(len(w)))) ** 2 + 1e-9); q = np.fft.rfftfreq(len(w), 1 / R); P = P[(q > 150) & (q < 1500)]; p, _ = find_peaks(P, distance=10); o.append(np.sort(P[p])[-12:].mean() - np.median(P))
    return np.mean(o)
def undo(shift):
    y = np.zeros(len(x))
    for a, b, d in parts: i, j = int((a - 46) * R), int((b - 46) * R); y[i:j] = (x + delay(x, d + shift))[i:j]
    return y
def minus():
    y = np.zeros(len(x))
    for a, b, d in parts: i, j = int((a - 46) * R), int((b - 46) * R); y[i:j] = (x - delay(x, 2 * d))[i:j]
    return y
o = [notes(undo(s)) for s in np.r_[np.linspace(-.075, -.004, 20), np.linspace(.004, .075, 20)]]
print(f"   untouched {notes(x):.2f} | sum at the measured delays {notes(undo(0)):.2f} | at 40 other delays: mean {np.mean(o):.2f}, highest {max(o):.2f} | sound less its copy two delays earlier {notes(minus()):.2f}")
