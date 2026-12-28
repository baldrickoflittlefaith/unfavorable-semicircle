"""errors.py NAME V.npy A.npy R.npy: how much of (V - A), which holds only compression errors, is in (R - A)? Prints the fitted delay, loudness and low cut, and c by band."""
import sys, numpy as np
from scipy.fft import rfft, irfft
from scipy.optimize import least_squares
FS = 44100; N = 1 << 18; G = 44100; L = N+2*G; name = sys.argv[1]
V, A, R = (np.load(x).astype(float) for x in sys.argv[2:5]); F = np.fft.rfftfreq(L, 1/FS); f = np.fft.rfftfreq(N, 1/FS); w = np.hanning(N)
def H(q, F): g, d, fc = q; return g*np.exp(-2j*np.pi*F*d/FS)*(1j*F/(1j*F+fc) if fc else 1)
def cut(x, q=None): return rfft((x if q is None else irfft(rfft(x)*H(q, F), L))[G:G+N]*w)
B = [(20, 170), (175, 500), (500, 5000)]; m = (f >= 1) & (f < 170); K = len(V)
ga = np.array([1/((V[k]@A[k])/(A[k]@A[k])) for k in range(K)]); ga = 1/np.median(ga)     # AAC copy to the Vorbis copy's loudness
A = A*ga; M = (V+A)/2; SM = np.array([cut(x)[m] for x in M]); SR = np.array([cut(x)[m] for x in R]); q = [None, None]
for h in (0, 1):
    i = np.arange(K) % 2 == h
    def e(p): z = (SR[i]-H(p, f[m])*SM[i]).ravel(); return np.r_[z.real, z.imag]
    q[1-h] = least_squares(e, [1, 0, 1.], x_scale=[.01, .1, 1], bounds=([.5, -20, 0], [2, 20, 20])).x
C = np.zeros((K, 3, 3))
for k in range(K):
    p = q[k % 2]; v, a, r = cut(V[k], p), cut(A[k], p), cut(R[k])
    for j, (lo, hi) in enumerate(B): b = (f >= lo) & (f < hi); d = v[b]-a[b]; C[k, j] = np.vdot(d, r[b]-a[b]).real, np.vdot(d, d).real, (abs(r[b]-a[b])**2).sum()
rng = np.random.default_rng(0); print(name, "| delay %.2f, loudness %.4f, low cut %.2f Hz ; other half %.2f %.4f %.2f" % (q[0][1], q[0][0], q[0][2], q[1][1], q[1][0], q[1][2]))
for j, (lo, hi) in enumerate(B):
    s = C[:, j]; T = s.sum(0); bs = [s[rng.integers(0, K, K)].sum(0) for _ in range(2000)]; lo5, hi5 = np.percentile([t[0]/t[1] for t in bs], [2.5, 97.5])
    print("   %4d-%4d Hz: c %.3f (%.3f to %.3f), pieces %.2f to %.2f | energy of R less A %.3f, R less V %.3f, times that of V less A" % (lo, hi, T[0]/T[1], lo5, hi5, (s[:, 0]/s[:, 1]).min(), (s[:, 0]/s[:, 1]).max(), T[2]/T[1], T[2]/T[1]+1-2*T[0]/T[1]))
