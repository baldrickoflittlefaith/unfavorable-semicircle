"""crimp_clock.py AUDIO_DIR : is there a steady clock in CRIMP's left side? Method of mnat's clock(), hull_ue4.rs (MIT, Copyright (c) 2026 MaheshNat), widened. Marks: CHECKS.txt, step 5"""
import sys, numpy as np; from box import load
def lines(x, lo=300, hi=21000):
    d = np.diff(x) ** 2; d = np.minimum(d, np.quantile(d, .999)); d -= d.mean(); n = 1 << 21; k = len(d) // n or 1; n = min(n, len(d)); w = np.hanning(n); P = sum(abs(np.fft.rfft(d[i * n:(i + 1) * n] * w)) ** 2 for i in range(k)); f = np.fft.rfftfreq(n, 1 / 44100); b = 400; m = len(P) // b; med = np.median(P[:m * b].reshape(m, b), 1); L = P / np.interp(np.arange(len(P)), (np.arange(m) + .5) * b, med); L[(f < lo) | (f > hi)] = 0; return f, L
A = sys.argv[1]
for nm, ch in (("hull", 0), ("broad0", 0), ("crimp", 0), ("crimp", 1)):
    C = []
    for c in "mw":
        x = np.asarray(load(f"{A}/{nm}.{c}.wav", ch)[0], float)
        if nm == "hull": x = x[:int(12.1 * 44100)]
        if nm == "broad0": x = x[60 * 44100:260 * 44100]
        h = len(x) // 2; C += [lines(x[:h]), lines(x[h:2 * h])]
    f = C[0][0]; J = np.min([np.maximum.reduce([np.roll(l, s) for s in (-2, -1, 0, 1, 2)]) if len(l) == len(f) else np.interp(f, g, np.maximum.reduce([np.roll(l, s) for s in (-2, -1, 0, 1, 2)])) for g, l in C], 0); o = []; q = J.copy()
    for _ in range(12): i = q.argmax(); o.append((round(float(f[i]), 2), round(float(q[i]), 1))); q[max(0, i - 40):i + 41] = 0
    i = [int(np.argmin(abs(f - r))) for r in (1829.7245, 4419.1909)]; print(nm, "side", ch, "lines over 12 in all four parts:", int((J > 12).sum()), "bins of", len(J), "| highest (Hz, times the median):", o, "| at HULL's and BROAD's clocks:", [round(float(J[k - 3:k + 4].max()), 1) for k in i])
