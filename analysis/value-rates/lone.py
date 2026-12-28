"""lone.py NAME SIDE RATE START SECONDS : the values at the clock: spectrum, heights, repeats."""
import sys, numpy as np; from values import *
n, s, R, a, d = sys.argv[1:6]; R = float(R); x, sr = load(n, s, float(a), float(d)); H, y, ph, B, up = fold(x, sr, R); v = read(y, sr, R, ph, B, up); print(n, len(v), "values; phase of the change", np.round(ph[::20], 2)); np.save(sys.argv[6], v) if len(sys.argv) > 6 else 0
u = v-v.mean(); N = 512; w = np.hanning(N); P2 = np.mean([np.abs(np.fft.rfft(u[i:i+N]*w))**2 for i in range(0, len(u)-N, N//2)], 0); f = np.fft.rfftfreq(N, 1/R); D = 10*np.log10(P2/P2.max())
print("spectrum of the values, dB by 1/32 of R/2:", " ".join("%.0f:%.0f" % (f[k*8], D[k*8:k*8+8].mean()) for k in range(32)))
F = np.abs(np.fft.rfft(u*np.hanning(len(u))))**2; g = np.fft.rfftfreq(len(u), 1/R); m = np.median(F.reshape(-1, 1)[:len(F)//101*101].reshape(-1, 101), 1).repeat(101); r = F[:len(m)]/m; o = []
for i in np.argsort(-r):
    if all(abs(g[i]-q) > 1 for q, _ in o): o.append((g[i], r[i]))
    if len(o) == 12: break
print("steady tones (Hz, times surroundings):", " ".join("%.2f:%.0f" % q for q in o))
h, e = np.histogram(v, 64, (-1, 1)); print("heights, share in 64 steps from -1 to 1 (per mille):", " ".join("%.0f" % q for q in h/len(v)*1000))
A = np.fft.irfft(np.abs(np.fft.rfft(u, 2*len(u)))**2)[:40000]; A /= A[0]; o = np.argsort(-A[9:])[:12]+9; print("largest likeness at lags over 8:", " ".join("%d:%.2f" % (k, A[k]) for k in o)); print("lags 1 to 32:", " ".join("%.2f" % q for q in A[1:33]))
Y = np.abs(np.fft.rfft(x*np.hanning(len(x))))**2; g = np.fft.rfftfreq(len(x), 1/sr); print("wave, dB by 100 Hz:", " ".join("%d:%.0f" % (k, 10*np.log10(Y[(g >= k) & (g < k+100)].mean()/Y.max())) for k in range(0, 6000, 100)))
