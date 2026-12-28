"""ir.py RETIO RECORD START : the way from record to RETIO as a row of delays (-3 to +3 s), over the whole sound: strongest places."""
import sys, numpy as np; from snd import *
a = read(sys.argv[1]); b = shift(read(sys.argv[2]), float(sys.argv[3]), 0, len(a)); N = 1 << 18; w = np.hanning(N); G = 0; P = 0
for i in range(0, len(a)-N, N//4): A = np.fft.rfft(a[i:i+N]*w); B = np.fft.rfft(b[i:i+N]*w); G = G+np.conj(B)*A; P = P+np.abs(B)**2
P = np.convolve(P, np.ones(201)/201, "same"); f = np.fft.rfftfreq(N, 1/SR); H = G/(P+1e-3*P.max()*0+1e-9)*((f > 100) & (f < 6000)); h = np.fft.fftshift(np.fft.irfft(H)); t = np.arange(N)-N//2; h /= np.median(np.abs(h))*1.48; o = np.argsort(-np.abs(h)); u = []
for i in o:
    if all(abs(t[i]-q) > 60 for q in u): u.append(t[i])
    if len(u) == 14: break
print("delay in samples (height in spreads):", "  ".join("%d (%.1f)" % (q, h[q+N//2]) for q in u)); c = N//2; print("around 0:", np.round(h[c-20:c+60]).astype(int))
