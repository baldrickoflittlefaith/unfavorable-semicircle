"""unstretch.py : GOLDEN's sound was lengthened by repeating pieces of 36.64 ms. Finds for each piece how far it goes back, and lays the new parts end to end. Used by the other programs here."""
from lib import *
F = 27.292217; P = FS/F; C = .30; MODE = 1107.3
def phase(x, t0):
    """Phase of the cut inside the block, from the share of large jumps in the second difference."""
    n = int(len(x)/P)-2; m = 200; d = np.abs(np.diff(x, 2)); u = ((np.arange(n)[:, None]+np.arange(m)/m)*P).astype(int); s = np.median(np.array([d[u+j] for j in range(8)]).max(0), 0); return s.argmax()/m, s.max()/np.median(s)
def back(x, c, lo=1070, hi=1150):
    """Way back of each piece, in samples, with its misfit and the spread of the wave there."""
    n = int(len(x)/P)-3; G = np.arange(0, int(P*.3), 6); s = np.round((np.arange(1, n)+c)*P+.07*P).astype(int); s = s[s > hi+5]; first = n-1-len(s); L = np.arange(lo, hi); xx = x.astype("f4"); A = xx[s[:, None]+G]
    E = np.array([((A-xx[s[:, None]+G-l])**2).mean(1) for l in L]).T; k = np.arange(len(s)); j = np.clip(E.argmin(1), 1, len(L)-2); a, b, e = E[k, j-1], E[k, j], E[k, j+1]
    if first: raise ValueError("start later")
    return L[j]+.5*(a-e)/(a-2*b+e+1e-9), np.sqrt(b), A.std(1)
def lay(x, c, q, e, sd, mode=MODE, lim=.15):
    """The source. A piece adds P - q new samples; the overlaps are averaged."""
    ok = (sd > 6) & (e < lim*sd+.5); w = np.where(ok, q, mode); st = np.r_[0, np.cumsum(P-w)]; N = int(st[-1]+P)+2; sm = np.zeros(N); ct = np.zeros(N)
    for k, s in enumerate(st):
        j = np.arange(int(np.ceil(s+.07*P)), int(s+.97*P)); v = (k+c)*P+j-s; h = v.astype(int); g = v-h; sm[j] += x[h]*(1-g)+x[h+1]*g; ct[j] += 1
    return np.where(ct > 0, sm/np.maximum(ct, 1), np.nan), ok, st
def source(t0, d, mode=MODE):
    x = read("GOLDEN", t0, d)*128+128; c, z = phase(x, t0); q, e, sd = back(x, c); y, ok, st = lay(x, c, q, e, sd, mode); y = y[np.isfinite(y)]; return y, ok, c, z, q, e, sd
