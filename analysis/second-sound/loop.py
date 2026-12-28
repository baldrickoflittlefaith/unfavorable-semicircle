"""loop.py WORK : the short loops under SECOND 2054 and 737: exact length, averaged round, picture."""
import sys, numpy as np; from feat import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
FS = 48000; fig, ax = plt.subplots(6, 1, figsize=(22, 24)); i = 0
def lines(x, sr, n=60):
    N = len(x); S = np.abs(np.fft.rfft((x-x.mean())*np.hanning(N), 4*N)); f = np.fft.rfftfreq(4*N, 1/sr); m = (f > 200) & (f < 6300); S, f = S[m], f[m]; b = 300*4; k = len(S)//b; r = S[:k*b]/np.repeat(np.median(S[:k*b].reshape(k, b), 1), b); L = []
    for _ in range(n): j = int(r.argmax()); L.append(f[j]); r[max(0, j-16):j+17] = 0
    return np.array(L)
def coh(F, t): return np.abs(np.exp(2j*np.pi*F*t).mean())
def rounds(x, sr, T):
    M = int(round(T*FS)); n = int(len(x)/sr/T)-1; t = (np.arange(n)[:, None]+np.arange(M)[None]/M)*T*sr; return np.interp(t, np.arange(len(x)), x)
for k, a, b, lo, hi in (("SECOND 2054", 0, 70.5, .02, .5), ("SECOND 2054", 45, 62, .02, .5), ("SECOND 737", 24.5, 43.3, .02, .7), ("SECOND 737", 44, 60, .02, .7), ("SECOND 2057", 0, 72, .02, .7), ("STRAND 1", 0, 39, .02, 1.2)):
    x = seven(k, FS)[int(a*FS):int(b*FS), 0].astype(float); F = lines(x, FS); T = np.exp(np.arange(np.log(lo), np.log(hi), 2e-6)); c = np.array([0.]*len(T))
    for s in range(0, len(T), 5000): c[s:s+5000] = np.abs(np.exp(2j*np.pi*F[None]*T[s:s+5000, None]).mean(1))
    j = int(np.argmax(c)); g0 = np.flatnonzero(c > .85*c[j])[0]; T0 = T[g0+int(np.argmax(c[g0:g0+int(.02/2e-6)]))] if c[j] > .6 else T[j]; w = np.linspace(-3e-5, 3e-5, 601); T0 = T0*(1+w[np.argmax([coh(F, T0*(1+e)) for e in w])]); R = rounds(x, FS, T0); m = R.mean(0); p, q = R[::2].mean(0), R[1::2].mean(0); like = np.corrcoef(p, q)[0, 1]; w2 = rounds(x, FS, T0*1.0137); 
    print("%s %.0f to %.0f s: %d lines, shortest loop %.6f s (%.2f a second), agreement %.3f; %d rounds; odd against even rounds %.3f; wrong length %.3f; share of the power in the loop %.3f" % (k, a, b, len(F), T0, 1/T0, coh(F, T0), len(R), like, np.corrcoef(w2[::2].mean(0), w2[1::2].mean(0))[0, 1], m.var()/x.var()))
    np.save(sys.argv[1]+"/loop%d.npy" % i, m); ax[i].plot(np.arange(len(m))/FS*1000, m, lw=.7); ax[i].set_title("%s %.0f-%.0f s, %.6f s" % (k, a, b, T0)); i += 1
plt.tight_layout(); plt.savefig(sys.argv[1]+"/loops.png", dpi=60)
