"""Whole-file self-likeness of FOND's left channel, one-bit version (which side of the middle). PY -B repeats.py FOND.f32(2 channels, raw 44.1 kHz)"""
import sys, numpy as np
from scipy.fft import rfft, irfft, next_fast_len
x = np.fromfile(sys.argv[1], "f4").reshape(-1, 2)[:, 0]; SR = 44100; s = np.where(x > -.15, 1, -1).astype("f4"); s -= s.mean(); n = len(s); N = next_fast_len(2 * n)
for nm, y in (("forwards", s), ("backwards", s[::-1])):
    r = irfft(rfft(s, N) * np.conj(rfft(y.copy(), N)), N); lag = np.arange(N); lag[lag > N // 2] -= N; ov = np.maximum(n - np.abs(lag), SR * 20); z = r / (ov ** .5 * s.var())   # spread about constant for unrelated noise
    k = np.abs(lag) > SR if nm == "forwards" else np.ones(N, bool); k &= lag >= 0 if nm == "forwards" else True; i = np.flatnonzero(k); sd = z[i].std(); o = i[np.argsort(-np.abs(z[i]))[:5000]]; seen = []
    for j in o:
        if all(abs(lag[j] - lag[q]) > 441 for q in seen): seen.append(j)
        if len(seen) == 12: break
    print(nm, [(round(float(lag[j]) / SR, 5), "r %.4f" % (r[j] / (n - abs(lag[j])) / s.var()), "%.1f sd" % (z[j] / sd)) for j in seen])
