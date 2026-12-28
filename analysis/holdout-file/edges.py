"""edges.py H.f32 OUT.npz : edges, clock and phases of the one-second pieces. H.f32 = the soundtrack as 32-bit floats at its own rate (44,100)."""
import sys, numpy as np
x = np.memmap(sys.argv[1], "<f4", "r"); fs = 44100; HOP = 49; W = 441
END = int(5495.77*fs); F = (1250., 2500., 5000.); D = {f: [] for f in F}; B = fs*60//HOP*HOP
def demod(y, i0, f):
    """sound times a wave of f, averaged over HOP samples"""
    s = y if f < 5000 else y*y-np.mean(y*y); c = s*np.exp(-2j*np.pi*f*((np.arange(len(y))+i0) % fs)/fs); return c.reshape(-1, HOP).mean(1)
for a in range(0, END//HOP*HOP, B):
    y = np.array(x[a:min(a+B, END//HOP*HOP)], float)
    for f in F: D[f].append(demod(y, a, f))
D = {f: np.concatenate(v) for f, v in D.items()}; n = len(D[1250.])
C = {f: np.concatenate([[0], np.cumsum(v)]) for f, v in D.items()}; P = {f: np.mean(abs(v)**2) for f, v in D.items()}
def gain(a, b, c): return sum((abs(C[f][b]-C[f][a])**2/(b-a)+abs(C[f][c]-C[f][b])**2/(c-b)-abs(C[f][c]-C[f][a])**2/(c-a))/P[f] for f in F)
H = fs/HOP; L, a0 = 1.00014, .02
for it in range(4):
    k = np.arange(0, int((n/H-a0)/L)+1); e = a0+k*L; R = []; w = (.3, .1, .05, .05)[it]
    for q in e:
        b = np.arange(max(5, int((q-w)*H)), min(n-5, int((q+w)*H))); lo = max(0, int((q-.95+0*w)*H)); hi = min(n, int((q+.95)*H)); b = b[(b > lo+20) & (b < hi-20)]
        if len(b) < 10: R.append((np.nan, 0)); continue
        g = gain(lo, b, hi); j = g.argmax(); R.append((b[j]/H, g[j]))
    R = np.array(R); ok = np.isfinite(R[:, 0]) & (R[:, 1] > np.nanmedian(R[:, 1])*.7); kk = k[ok]; y = R[ok, 0]
    for _ in range(8): c = np.polyfit(kk, y, 1); r = y-np.polyval(c, kk); m = abs(r) < max(3*1.48*np.median(abs(r)), 2/H); kk, y = kk[m], y[m]
    L, a0 = c; print("round", it, "length %.7f s = %.3f samples, first edge %.4f s, used %d of %d, spread %.2f ms" % (L, L*fs, a0, len(kk), len(k), 1e3*np.median(abs(y-np.polyval(c, kk)))*1.48))
K = len(k); ph = np.zeros((K, 3), complex); rate = np.full((K, 3), np.nan)
for i in k:
    a, b = int((a0+i*L+.03)*H), int((a0+(i+1)*L-.03)*H)
    if a < 0 or b > n: continue
    for j, f in enumerate(F):
        v = D[f][a:b]; ph[i, j] = v.mean()/np.mean(abs(v)**2)**.5; q = np.fft.fft(v, 1 << 16); fr = np.fft.fftfreq(1 << 16, 1/H); s = abs(fr) < 3; rate[i, j] = f+fr[s][abs(q[s]).argmax()]
np.savez(sys.argv[2], k=k, edge=a0+k*L, L=L, a0=a0, ph=ph, rate=rate, found=R, res=np.where(ok, R[:, 0]-(a0+k*L), np.nan))
for j, f in enumerate(F):
    g = abs(ph[:, j]) > .5; q = rate[g, j]; print("rate at %.0f: %d pieces with a steady phase (over 0.5), median %.4f, half of them within %.4f" % (f, g.sum(), np.median(q), np.median(abs(q-np.median(q)))))
r = R[ok, 0]-(a0+k[ok]*L); kk = k[ok]
print("residuals by tenth of the sound, median in ms:", np.round([1e3*np.median(r[(kk >= K*t//10) & (kk < K*(t+1)//10)]) for t in range(10)], 2))
