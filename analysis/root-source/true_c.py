"""true_c.py V.npy A.npy ORIGINAL.npy: the c a sound made from the known original must give, worked out from the two copies' own errors."""
import sys, numpy as np
from scipy.fft import rfft
N = 1 << 18; G = 44100; f = np.fft.rfftfreq(N, 1/44100); w = np.hanning(N); V, A, O = (np.load(x).astype(float) for x in sys.argv[1:4])
A = A*np.median([(v@a)/(a@a) for v, a in zip(V, A)]); g = np.median([(v@o)/(o@o) for v, o in zip((V+A)/2, O)]); C = np.zeros((3, 2))
for v, a, o in zip(V, A, O*g):
    x, y, z = (rfft(s[G:G+N]*w) for s in (v, a, o)); d = x-y
    for j, (l, h) in enumerate([(20, 170), (175, 500), (500, 5000)]): b = (f >= l) & (f < h); C[j] += np.vdot(d[b], z[b]-y[b]).real, np.vdot(d[b], d[b]).real
print("   true c by band:", *["%.3f" % (p/q) for p, q in C])
