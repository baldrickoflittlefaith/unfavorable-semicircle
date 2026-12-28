"""subtract.py NAME SIDE RECORD T0 OUT.npy : takes the record out of the soundtrack. A filter from record to soundtrack (steady over the whole sound; worked out on one half of the 1-s blocks, judged on the other); share explained by pitch; what is left is saved (44,100 a second)."""
import sys, numpy as np; from sounds import *; from follow import find
f, ch, sr, _ = find(sys.argv[1]); a = read(f, 0, 600, ch, 44100)[int(sys.argv[2])].astype(float); b = read(sys.argv[3], 0, 600, 1, 44100)[0].astype(float); d = int(round(float(sys.argv[4])*44100)); b = np.r_[np.zeros(max(0, d)), b[max(0, -d):]]; n = min(len(a), len(b)); a, b = a[:n], b[:n]; N = 8192; H = N//4; w = np.sin(np.pi*(np.arange(N)+.5)/N); st = np.arange(0, n-N, H); A = np.stack([np.fft.rfft(a[i:i+N]*w) for i in st]); B = np.stack([np.fft.rfft(b[i:i+N]*w) for i in st]); odd = (st//44100) % 2 == 1
F = lambda k: (np.conj(B[k])*A[k]).sum(0)/((np.abs(B[k])**2).sum(0)*(1+1e-3)+1e-9); H1, H2 = F(~odd), F(odd); r1 = A[odd]-H1*B[odd]; r2 = A[~odd]-H2*B[~odd]; pw = lambda x, lo, hi: (np.abs(x[:, int(lo*N/44100):int(hi*N/44100)])**2).sum()
print(sys.argv[1], "| share of the soundtrack that the record explains, on seconds not used for the filter:")
for lo, hi in ((20, 80), (80, 160), (160, 320), (320, 640), (640, 1280), (1280, 2500), (2500, 5000), (5000, 10000)): e = 1-(pw(r1, lo, hi)+pw(r2, lo, hi))/(pw(A[odd], lo, hi)+pw(A[~odd], lo, hi)); print("  %5d to %5d Hz: %5.1f%%  (level of the band %.0f dB)" % (lo, hi, 100*e, 10*np.log10(pw(A, lo, hi)/len(st)+1e-9)))
HH = F(np.ones(len(st), bool)); y = np.zeros(n); z = np.zeros(n)
for i, x in zip(st, A-HH*B): y[i:i+N] += np.fft.irfft(x, N)*w; z[i:i+N] += w*w
np.save(sys.argv[5], (y/np.maximum(z, .1)).astype("f4"))
