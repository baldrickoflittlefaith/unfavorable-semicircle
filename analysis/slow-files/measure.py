"""Shared measurements A (edge), B (clock) and C (values) of CHECKS.txt. Input: pieces at 16,000 samples a second."""
import numpy as np, scipy.fft as sf
from scipy.ndimage import median_filter, uniform_filter1d
FS = 16000; N = 1 << 19; rng = np.random.default_rng(1)
G = np.geomspace(5, 7990, 1201); GC = np.sqrt(G[1:]*G[:-1])


def sides(a):
    """name, pieces as float32. Left minus right only if it is more than -50 dB of the louder side."""
    a = a.astype("f4")/32768
    if len(a) == 1: return [("one", a[0])]
    d = a[0]-a[1]; big = max(a[0].std(), a[1].std(), 1e-9)
    if d.std() < big*.00316: return [("both", a[0])]
    return [("L", a[0]), ("R", a[1]), ("L-R", d/2)]


def spectrum(X):
    """mean power of X (pieces, N) in fine blocks of 2^17"""
    b = X.reshape(-1, 1 << 17); b = b[np.abs(b).max(1) > 1e-3]
    if not len(b): return np.zeros((1 << 16)+1)
    w = np.hanning(1 << 17).astype("f4"); s = 0
    for v in b: s = s+np.abs(sf.rfft((v-v.mean())*w)).astype('f8')**2
    return s/len(b)


def edge(S):
    """sharpest drop (dB), pitch"""
    f = np.fft.rfftfreq(1 << 17, 1/FS); c = np.r_[0, np.cumsum(S)]; i = np.searchsorted(f, G); n = np.maximum(i[1:]-i[:-1], 1); db = 10*np.log10((c[i[:-1]+n]-c[i[:-1]])/n+1e-9); best = (0, 0.)
    for k in np.flatnonzero((GC > 9) & (GC < 4300)):
        x = GC[k]; lo = (GC > x/1.12) & (GC < x/1.025); hi = (GC > x*1.025) & (GC < x*1.12); far = (GC > x*1.12) & (GC < min(x*2, 7900)); d = np.median(db[lo])-max(np.median(db[hi]), np.median(db[far]))
        if d > best[0]: best = (float(d), float(x))
    return best


def flatten(X, S=None):
    """pieces made flat in pitch (steps of about 3%), padded to twice the rate so that squares don't fold. Spectra are returned."""
    out = []
    for v in X:
        F = sf.rfft(v.astype('f8')-v.mean()).astype('c8'); p = np.abs(F).astype('f8')**2; f = np.arange(len(p))*FS/N; c = np.r_[0, np.cumsum(p)]; h = np.maximum(30, (f*.03*N/FS)).astype(int); k = np.arange(len(p)); a = np.maximum(k-h, 0); b = np.minimum(k+h, len(p)); m = (c[b]-c[a])/(b-a)
        F = (F/np.sqrt(m+c[-1]/len(p)*1e-9+1e-12)).astype('c8'); F[f < 5] = 0; out.append(F)
    return out


def clock(Fs):
    """line strength at every rate 20 to 8,000: power of the squared flat wave over its surroundings"""
    s = 0
    for F in Fs:
        P = np.zeros(N+1, complex); P[:len(F)] = F; P[N//2] = 0; y = sf.irfft(P, 2*N); y /= y.std()+1e-12; np.clip(y, -6, 6, out=y); y = y*y; Q = np.abs(sf.rfft(y-y.mean())).astype('f8')**2; s = s+Q[:int(8100*N*1/FS)+1]
    f = np.arange(len(s))*FS/N; m = median_filter(s, 301, mode="nearest"); r = s/(m+1e-20); r[(f < 20) | (f > 8000)] = 0; return f, r


class Ties:
    """Short blocks of the flat wave. tie(r): for each pitch f the likeness of X(f) with conj X(r-f) and of X(f+r) with X(f), clock removed."""
    def __init__(self, Fs, B, most=6000):
        st = np.arange(0, N-B, B//2); self.B = B; w = np.hanning(B).astype("f4"); Y = []; T = []
        for F in Fs:
            y = sf.irfft(F, N); y = y/(y.std()+1e-12); b = np.lib.stride_tricks.sliding_window_view(y, B)[st]; e = b.std(1); ok = e > .05; Y.append((b[ok]*w).astype("f4")); T.append(st[ok]/FS)
        self.Y = np.concatenate(Y); self.T = np.concatenate(T); k = max(1, int(np.ceil(len(self.Y)/most))); self.Y = self.Y[::k]; self.T = self.T[::k]; self.n = len(self.Y)
        self.X = sf.rfft(self.Y, axis=1); self.f = np.arange(B//2+1)*FS/B; self.pw = (np.abs(self.X)**2).mean(0)+1e-12; self.tone = np.convolve(self.pw > 6*median_filter(self.pw, 41, mode="nearest"), np.ones(5), "same") > 0
    def tie(self, r):
        B = self.B; t = np.arange(B)/FS; Z = sf.fft(self.Y*np.exp(-2j*np.pi*r*t).astype("c8"), axis=1)*np.exp(-2j*np.pi*r*self.T).astype("c8")[:, None]; X = self.X; H = B//2+1; o = []
        for q, a in ((Z[:, (-np.arange(H)) % B], X), (Z[:, :H], np.conj(X))): o.append(np.abs((a*q).mean(0))/np.sqrt(self.pw*(np.abs(q)**2).mean(0)+1e-20))
        return o
    def level(self, r):
        """middle tie and share of pitches over 0.15 or 4/sqrt(blocks/2), whichever is larger"""
        C = self.tie(r); f = self.f; g = FS/self.B; tn = self.tone.astype(float); ok1 = (f > 3*g) & (f < r/2-3*g) & (r-f < 7800) & ~self.tone & (np.interp(r-f, f, tn) == 0); ok2 = (f > 3*g) & (f+r < 7800) & (f < r) & ~self.tone & (np.interp(r+f, f, tn) == 0); v = np.r_[C[0][ok1], C[1][ok2]]
        return (float(np.median(v)), float((v > 4/np.sqrt(self.n/2)).mean()), len(v)) if len(v) >= 10 else (0., 0., len(v))


def interp(F, step, start, M=1):
    """the wave with spectrum F (N samples) at start + n*step (in samples), by oversampling 8 times and straight lines"""
    y = sf.irfft(F, N*8)*8; q = (start+np.arange(int((N-abs(start)-2)/step))*step)*8; k = q.astype(int); a = q-k; return y[k]*(1-a)+y[k+1]*a
