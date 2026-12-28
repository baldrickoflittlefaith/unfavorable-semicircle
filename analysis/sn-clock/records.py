"""The values at the clock, and whether they come in records of 2, 4 or 8. The Fourier power of the values and of their size at whole eighths of the clock, each over its own surroundings; ordinary sound has nothing there."""
import numpy as np
from detect import *
from scipy.stats import chi2
def refine(x, r, B):
    "the rate to a tenth of a turn over the sound, by the swing"
    J = Join(x, B); T = len(x)/SR; c = r+np.linspace(-1, 1, 9)*.8/T; s = [J.swing(q)[0] for q in c]; r = c[int(np.argmax(s))]; c = r+np.linspace(-1, 1, 5)*.16/T; s = [J.swing(q)[0] for q in c]; r = c[int(np.argmax(s))]
    o = J.share(r, 24); return r, np.argmax(o)/24/r, J
def values(x, r, B):
    r, p, J = refine(np.asarray(x, float), r, B); return r, at(J.y, np.arange(p, len(x)/SR-1/r, 1/r))
def eighths(v, per=8):
    """(chi-square, degrees, chance) for lines at j/per, j = 1 .. per/2, of the values and of their size; and the highest of the same at periods 7, 9, 11, 13"""
    v = v-v.mean(); out = []
    for q in (per, 7, 9, 11, 13):
        c = d = 0
        n = len(v)//(q*8)*(q*8)
        if n < 8*q*2: return (0, 1, 1.), 1.
        for s in (v[:n], np.abs(v[:n]), np.r_[0, np.abs(np.diff(v[:n]))]):
            s = s-uniform_filter1d(s, 65); P_ = np.abs(rfft(s))**2
            for j in range(1, q//2+1):
                i = j*n//q; a, b = max(2, i-24), min(len(P_), i+25); bg = np.median(np.r_[P_[a:i-1], P_[i+2:b]])/np.log(2); c += min(P_[i]/bg, 40)*(2 if 2*j != q else 1); d += 2 if 2*j != q else 1
        out.append((c, d, float(chi2.logsf(c, d)/np.log(10))))
    return out[0], min(o[2] for o in out[1:])
