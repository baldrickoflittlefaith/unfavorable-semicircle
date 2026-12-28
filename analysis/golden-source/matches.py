"""matches.py DIR : where each 8 s of the sound comes again. -> matches.npy (start, distance, likeness)"""
import sys, numpy as np
from scipy.signal import decimate
from scipy.fft import rfft, irfft, next_fast_len
D = sys.argv[1]; X = np.load(D+"/low.npy", mmap_mode="r"); q = 20; fs = 220.5
x = np.concatenate([decimate(np.asarray(X[a:a+q*200000+q*400], "f4")/100, q, ftype="fir")[(200 if a else 0):200200 if a+q*200400 < len(X) else None] if 0 else decimate(np.asarray(X[max(0, a-q*200):a+q*200200], "f4")/100, q, ftype="fir")[(200 if a else 0):][:200000] for a in range(0, len(X), q*200000)]).astype("f4"); np.save(D+"/x220.npy", x)
x = x-np.median(x); w = int(8*fs); N = next_fast_len(len(x)+w, real=True); Z = rfft(x, N); c1 = np.r_[0, np.cumsum(x.astype("f8"))]; c2 = np.r_[0, np.cumsum(x.astype("f8")**2)]; n = len(x)-w; mu = (c1[w:w+n]-c1[:n])/w; sd = np.sqrt(np.maximum(c2[w:w+n]-c2[:n]-w*mu*mu, 1)).astype("f4"); O = []
for t in np.arange(0, 20020, 8.):
    a = int(t*fs)
    if a+w > n: break
    y = x[a:a+w]-x[a:a+w].mean(); s = np.sqrt((y*y).sum())
    if s < 40: continue
    c = irfft(Z*np.conj(rfft(y, N)), N)[:n]/np.maximum(sd, 40)/s; c[max(0, a-200):a+200] = 0
    for _ in range(12):
        i = int(c.argmax())
        if c[i] < .6: break
        O.append((a/fs, (i-a)/fs, c[i])); c[max(0, i-200):i+200] = 0
np.save(D+"/matches.npy", np.array(O)); O = np.array(O); print("windows with a match:", len(np.unique(O[:, 0])), "of", len(np.arange(0, 20020, 8.))); d = np.round(np.abs(O[:, 1]), 1); u, k = np.unique(d, return_counts=True); i = k.argsort()[::-1][:40]
for j in i: print("distance %8.1f s: %4d windows, median likeness %.3f" % (u[j], k[j], np.median(O[d == u[j], 2])))
