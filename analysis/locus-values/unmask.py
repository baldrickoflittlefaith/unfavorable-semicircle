"""unmask.py: the sound ends at 0.475 of the clock, so a slow wave (one number in about 20 values) that changes sign at every value is missing. It is found from the values themselves:
heights that are rare in a histogram (one for even, one for odd places, learned from the data) are moved towards common ones, only the missing pitches of the result are kept, and this is repeated."""
import numpy as np, scipy.fft as sf
from scipy.ndimage import gaussian_filter1d
def unmask(v, g=2, it=60, cut=.468, s0=5., s1=.7, low=0., prior=None):
    """v in units of 1/128. Returns the filled wave and the histograms. low: pitches below this are free too (slow drift)"""
    n = len(v); F = sf.rfft(v); q = np.arange(len(F))/n; free = (q > cut) | (q < low); x = v.copy(); G = np.arange(-180, 181, .5); par = np.arange(n) % g; H = []
    for i in range(it):
        s = s0*(s1/s0)**(i/(it-1)); y = np.empty(n); H = []
        for k in range(g):
            t = x[par == k]; h = np.histogram(t, np.r_[G-.25, G[-1]+.25])[0].astype(float); h = gaussian_filter1d(h, max(s*.5, .5)*2)+1e-3*len(t)/len(G); H.append(h)
            a = gaussian_filter1d(h*G, s*2); b = gaussian_filter1d(h, s*2); y[par == k] = np.interp(t, G, a/b)
        Y = sf.rfft(y); Y[~free] = F[~free]; x = sf.irfft(Y, n)
    return x, H
