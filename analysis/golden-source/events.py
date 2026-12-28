"""events.py DIR : rate of the source from the moments of single narrow dips and peaks: strength of a steady grid, 150 to 200 a second, summed over stretches."""
import sys, glob, os, numpy as np
from scipy.signal import find_peaks
D = sys.argv[1]; fs = 4410.
def events(y):
    o = []
    for z in (-y, y):
        p, q = find_peaks(z, prominence=25, width=(None, 1.6*fs/172)); a, b, c = z[p-1], z[p], z[p+1]; o.append(p+.5*(a-c)/(a-2*b+c-1e-9))
    return np.sort(np.concatenate(o))/fs
if __name__ == "__main__":
    R = np.arange(150, 200, .01)
    for W in (4., 12., 40.):
        S = np.zeros(len(R)); n = 0
        for g in sorted(glob.glob(D+"/run_*.npy")):
            e = events(np.load(g).astype("f8"))
            for t in np.arange(0, e[-1]-W/2, W):
                k = e[(e >= t) & (e < t+W)]
                if len(k) > 20: S += np.abs(np.exp(2j*np.pi*np.outer(R, k-t)).sum(1))**2/len(k); n += 1
        S /= n; o = []; q = S.copy()
        for _ in range(8): i = q.argmax(); o.append("%.2f(%.2f)" % (R[i], q[i])); q[max(0, i-int(150/W)):i+int(150/W)] = 0
        print("stretches of %.0f s, %d: strongest %s | typical %.2f" % (W, n, " ".join(o), np.median(S)), flush=True)
