"""reset2.py LETTERS.npz RESET.npz KEY.npy : what lies between the two averages? Transfer from HOLDOUT to RESET by frequency (all characters with 90 copies or more), and what is left when it is taken off."""
import sys, numpy as np
from scipy.signal import resample_poly
a = np.load(sys.argv[1]); b = np.load(sys.argv[2]); A = a["avg"].astype(float); pa = int(a["pad"]); R = b["avg"].astype(float); N = 4096; w = np.hanning(N); Sxy = 0; Sxx = 0; Syy = 0; T = []
for g in range(len(A)):
    if a["n"][g] < 90: continue
    y = resample_poly(R[g], 147, 160); m = min(len(y), A.shape[1]); x, y = A[g][:m], y[:m]; c = np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(y).conj(), m); k = int(c.argmax()); k = k-m if k > m/2 else k; y = np.roll(y, k); F = np.fft.rfftfreq(m); C = np.fft.rfft(x)*np.fft.rfft(y).conj(); s = (F > .01) & (F < .1); t = 0.
    for _ in range(8): ph = np.angle(C*np.exp(2j*np.pi*F*t)); u = abs(C)*s*(abs(ph) < 1); t -= np.sum(u*F*ph)/np.sum(u*F*F)/2/np.pi
    y = np.fft.irfft(np.fft.rfft(y)*np.exp(-2j*np.pi*F*t), m); T.append((x, y))
    for i in range(pa+100, m-pa-N, N//2): X, Y = np.fft.rfft(w*x[i:i+N]), np.fft.rfft(w*y[i:i+N]); Sxy = Sxy+Y*X.conj(); Sxx = Sxx+abs(X)**2; Syy = Syy+abs(Y)**2
Hf = Sxy/Sxx; coh = abs(Sxy)**2/Sxx/Syy; f = np.fft.rfftfreq(N)*44100
print("Hz, level, phase in degrees, coherence")
for q in (11, 22, 43, 86, 150, 300, 600, 1000, 1500, 2000, 3000, 4000, 5000, 7000, 9000, 12000): i = max(1, int(round(q/44100*N))); print("%6.0f  %.3f  %+.1f  %.4f" % (f[i], abs(Hf[i]), np.degrees(np.angle(Hf[i])), coh[i]))
key = np.load(sys.argv[3], allow_pickle=True).item(); G = [g for g in range(len(A)) if a["n"][g] >= 90]; print("sign, copies, level, left over with one level, left over with the level by frequency taken off (full height = 1)")
for g, (x, y) in zip(G, T):
    s = slice(pa+300, len(x)-pa-300); q = (x[s]@y[s])/(x[s]@x[s]); X = np.fft.rfft(x); h = np.interp(np.fft.rfftfreq(len(x))*44100, f, abs(Hf)); z = np.fft.irfft(X*h, len(x)); print("%-4r %4d %.3f  %.4f  %.4f" % (key[g], a["n"][g], q, (y/q-x)[s].std(), ((y-z)/q)[s].std()))
