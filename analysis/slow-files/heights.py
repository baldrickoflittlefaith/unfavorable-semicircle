"""C, heights. Values one a step, 600 in a row, at rates around twice the edge and 12 starting places. Crowding of the values on few heights, over the middle of the 12 places."""
import numpy as np, scipy.fft as sf
from measure import FS, N
def undo_opus(x, c=4*3/FS):
    m = x+c*np.r_[0, np.cumsum(x)[:-1]]; return m+c*np.r_[0, np.cumsum(m)[:-1]]
def crowd(V):
    """V (places, values): mean log share of the others within about 1/128 of the range"""
    lo, hi = np.quantile(V, .005), np.quantile(V, .995); q = np.clip(((V-lo)/(hi-lo+1e-9)*255).astype(int)+2, 0, 259); H = np.stack([np.bincount(v, minlength=260) for v in q]).astype(float); K = H.copy(); K[:, 1:] += .6*H[:, :-1]; K[:, :-1] += .6*H[:, 1:]; n = V.shape[1]
    return np.take_along_axis(np.log((K-1).clip(0)/n+1/n), q, 1).mean(1)
def scan(x, r0, r1, n=600, places=12):
    """best contrast (crowding over the middle place), its rate and place, and crowding"""
    n = min(n, int(len(x)/FS*r0)-2)
    if n < 100: return (0., 0., 0, 0.)
    up = 4; y = sf.irfft(sf.rfft(x), len(x)*up)*up; best = (-9., 0., 0, 0.); r = r0; k = np.arange(n)
    while r <= r1:
        s = FS*up/r; t = (np.arange(places)[:, None]*s/places+k*s); j = np.minimum(t.astype(int), len(y)-2); a = t-j; V = y[j]*(1-a)+y[j+1]*a; c = crowd(V); m = float(c.max()-np.median(c))
        if m > best[0]: best = (m, r, int(c.argmax()), float(c.max()))
        r *= 1+.15/n
    return best
def hold_tops(x, low=.98):
    """quot_read.py's repair at 16,000 a second: clipped tops are flat, the drift is moved so that they stay at 1. Unchanged if fewer than 5% of the places are flat tops."""
    w = np.lib.stride_tricks.sliding_window_view(x, 40)[::4]; r = np.ptp(w, axis=1); m = w.mean(1); i = np.arange(len(m))*4+20; top = np.array([m[max(0, k-125):k+125].max() for k in range(len(m))]); ok = (r < .008) & (m > top-.03) & (m > low)
    if ok.mean() < .05: return x
    b = np.interp(np.arange(len(x)), i[ok], m[ok]); return x-(np.convolve(np.pad(b, 800, mode="edge"), np.ones(1601)/1601, "valid")-1)
