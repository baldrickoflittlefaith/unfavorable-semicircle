"""Exact length of the repeat, and the average of the aligned copies.  PY -B fold.py FOND.f32 OUT.f32"""
import sys, numpy as np
from scipy.fft import rfft, irfft, rfftfreq, next_fast_len
x = np.fromfile(sys.argv[1], "f4").reshape(-1, 2)[:, 0]; SR = 44100; L0 = round(258.19578 * SR); n = len(x); M = 1 << 18; w = np.hanning(M).astype("f4")
def shift(a, b):
    r = irfft(rfft(a * w, 2 * M) * np.conj(rfft(b * w, 2 * M))).astype("f8"); k = int(np.argmax(np.r_[r[-50:], r[:50]])) - 50; y = [r[(k + d) % (2 * M)] for d in (-1, 0, 1)]; return k + (y[0] - y[2]) / (2 * (y[0] - 2 * y[1] + y[2]))
lag = []
for c in range(1, 7):
    g = [shift(x[p + c * L0:p + c * L0 + M], x[p:p + M]) for p in range(M, min(L0, n - c * L0) - 2 * M, 20 * SR)]; lag.append(c * L0 + float(np.median(g))); print(f"copy {c}: lag {lag[-1]:.3f} samples (spread {max(g)-min(g):.3f}, {len(g)} places); per repeat {lag[-1]/c:.4f}")
c = np.arange(1, 7); P = float((c * lag).sum() / (c * c).sum()); L = int(P); print("fitted length %.4f samples = %.7f s; left over per copy" % (P, P / SR), np.round(np.array(lag) - c * P, 3), "; repeats in the file %.4f" % (n / P))
pad = 4096; C = []
for c in range(6):
    s = c * P; i = int(s); a = max(0, i - pad); y = x[a:i + L + pad]; N = next_fast_len(len(y), real=True); y = irfft(rfft(y, N) * np.exp(2j * np.pi * rfftfreq(N) * (s - i)), N)[i - a:i - a + L]; C.append(y.astype("f4"))
m = np.mean(C, 0); d = np.std(C, 0) * (6 / 5) ** .5
f = lambda z: np.array([(np.abs(rfft(z[p:p + 4096] * np.hanning(4096))) ** 2) for p in range(0, L - 4096, 40960)]).mean(0); A = f(m); D = np.mean([f(c - m) for c in C], 0) * 6 / 5; fr = rfftfreq(4096, 1 / SR)
print("strength %.4f, difference between copies %.4f" % (m.std(), np.sqrt((d ** 2).mean()))); print("sound above that difference, dB, by pitch:", {f"{a}-{b}": round(float(10 * np.log10(A[(fr >= a) & (fr < b)].sum() / D[(fr >= a) & (fr < b)].sum())), 1) for a, b in ((20, 100), (100, 500), (500, 1000), (1000, 2000), (2000, 4000), (4000, 8000), (8000, 12000), (12000, 16000))})
print("part 7 (0.45 of a copy) against the average: likeness %.4f" % np.corrcoef(x[round(6 * P):], m[:n - round(6 * P)][:n - round(6 * P)])[0, 1]); m.astype("f4").tofile(sys.argv[2])
