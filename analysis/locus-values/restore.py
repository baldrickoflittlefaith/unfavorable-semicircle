"""restore.py NPY OUT: puts back the missing top of the band (the sound ends at 0.475 of the clock) by alternating projections.
The wave keeps its measured pitches under 0.47 r; above it, the pitches of the values rounded to the nearest step of 1/128 are used, where the rounding is safe. Prints the scatter around whole steps, and the same for a wrong step size."""
import sys, numpy as np, scipy.fft as sf
def restore(v, step=1/128, it=30, cut=.47, soft=None):
    n = len(v); F = sf.rfft(v); q = np.arange(len(F))/n; hi = q > cut; x = v.copy()
    for i in range(it):
        k = np.round(x/step)*step; G = sf.rfft(k); G[~hi] = F[~hi]; x = sf.irfft(G, n)
    return x, float(np.std(x/step-np.round(x/step)))
if __name__ == "__main__":
    v = np.load(sys.argv[1]).astype("f8"); a, b = int(sys.argv[2]), int(sys.argv[3])
    for s in (100, 110, 116, 120, 122, 124, 126, 127, 128, 129, 130, 132, 134, 136, 140, 150): x, e = restore(v[a:b], 1/s); print(s, round(e, 4))
