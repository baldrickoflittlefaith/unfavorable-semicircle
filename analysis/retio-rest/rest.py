"""rest.py SOUND RECORD_ON_CLOCK_START RECORD : the remainder by itself: does its wave return (delays 0.05 to 100 s, 100 to 700 Hz)? Which steady rates (1 to 200 a second) has its loudness? The record's own for comparison."""
import sys, numpy as np; from snd import *; from scipy.signal import butter, sosfiltfilt, resample_poly
r = read(sys.argv[1]); b = shift(read(sys.argv[3]), float(sys.argv[2]), 0, len(r))
for nm, x in (("remainder", r), ("record", b)):
    y = resample_poly(sosfiltfilt(butter(4, [100, 700], "band", fs=SR, output="sos"), x), 1, 20); fs = SR/20; N = 1 << 20
    for t0, t1 in ((2, 95), (100, 202)):
        u = y[int(t0*fs):int(t1*fs)]; X = np.abs(np.fft.rfft(u, N))**2; W = X/(np.convolve(X, np.ones(2001)/2001, "same")+1e-9*X.max()); f = np.fft.rfftfreq(N, 1/fs); W[(f < 110) | (f > 690)] = 0; c = np.fft.irfft(W)[:int(.6*len(u))]; c = c/c[0]*len(u)/(len(u)-np.arange(len(c))); k = np.arange(len(c)) > .05*fs; z = np.where(k, np.abs(c), 0); s = 1.48*np.median(z[k]); q = []
        for i in np.argsort(-z):
            if all(abs(i-j) > 20 for j in q): q.append(i)
            if len(q) == 4: break
        print("%-10s %3d-%3d s: wave returns after " % (nm, t0, t1)+", ".join("%.4f s (likeness %.3f, %.1f spreads)" % (i/fs, c[i], z[i]/s) for i in q))
for lo, hi in ((100, 700), (900, 2200), (2500, 8000)):
    e = sosfiltfilt(butter(3, [lo, hi], "band", fs=SR, output="sos"), r)**2; h = 64; m = len(e)//h; v = np.log(e[:m*h].reshape(m, h).mean(1)+1e-3*e.mean()); v = v[int(SR/h):int(202*SR/h)]; v -= v.mean(); F = np.abs(np.fft.rfft(v*np.hanning(len(v))))**2; f = np.fft.rfftfreq(len(v), h/SR); W = F/np.convolve(F, np.ones(301)/301, "same"); k = (f > 1) & (f < 200); o = [i for i in np.argsort(-np.where(k, W, 0))[:6]]; print("loudness %d-%d Hz, strongest steady rates: " % (lo, hi)+", ".join("%.4f a second = %.2f samples (%.1f)" % (f[i], SR/f[i], W[i]) for i in o)+" | at 23.799: %.1f, 47.598: %.1f" % tuple(W[np.abs(f-q).argmin()-1:np.abs(f-q).argmin()+2].max() for q in (SR/1853, 2*SR/1853)))
