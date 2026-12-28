"""The clock of one sound: candidates from the lines of the fourth power, each then tried as values joined by straight lines."""
import numpy as np
from lib import *
from scipy.ndimage import uniform_filter1d
def lines(x, lo, hi, B, bws=(1500, 60), sr=SR):
    """rates; for each whitening width (Hz) the line strength of x^2 and x^4 over its surroundings. Pitches above B are left out, with a soft edge."""
    x = np.asarray(x, float); n = len(x); x = (x-x.mean())*np.hanning(n)**.25; F0 = rfft(x); fr = np.arange(len(F0))*sr/n; edge = np.clip((B*1.08-fr)/(B*.16), 0, 1); o = {}
    for bw in bws:
        p = np.sqrt(np.maximum(uniform_filter1d(np.abs(F0)**2, max(3, int(bw*n/sr))), 0)); F = F0/(p+1e-4*p.max()+1e-12)*edge; F[fr < 30] = 0; m = n*UP; y = irfft(np.r_[F, np.zeros(m//2+1-len(F))], m)*UP if m//2+1 >= len(F) else irfft(F[:m//2+1], m)
        w = np.hanning(m); w /= w.sum(); y -= (w*y).sum(); N = next_fast_len(2*m); f = np.arange(N//2+1)*sr*UP/N; i = (f >= lo) & (f <= hi)
        for e in (2, 4): s = np.abs(rfft(w*y**e, N))[i]; o[bw, e] = s/(median_filter(s, 201, mode="nearest")+1e-30)
    return f[i], o
def upsample(x, U=8):
    n = len(x); F = rfft(x-x.mean()); return irfft(np.r_[F, np.zeros(n*U//2+1-len(F))], n*U)*U
def at(y, t, U=8):
    t = np.asarray(t)*SR*U; i = np.clip(t.astype(int), 0, len(y)-2); f = t-i; return y[i]*(1-f)+y[i+1]*f
class Join:
    """share(r): for 12 starts the share of the wave explained when values read r times a second are joined by straight lines (both below B)."""
    def __init__(s, x, B): s.n = len(x); s.x = x; s.y = upsample(x); s.t = np.arange(s.n)/SR; s.k = int(B*s.n/SR); s.F = rfft((x-x.mean())*np.hanning(s.n))[:s.k]; s.w = np.hanning(s.n); s.e = (np.abs(s.F)**2).sum()
    def share(s, r, m=12):
        o = np.empty(m)
        for j in range(m): k = np.arange(j/m/r, s.n/SR+1/r, 1/r); v = np.interp(s.t, k, at(s.y, k)); o[j] = 1-(np.abs(rfft((v-v.mean())*s.w)[:s.k]-s.F)**2).sum()/s.e
        return o
    def swing(s, r, m=12):
        """size of the one-turn wave of share over the start: a clock turns once a step"""
        o = s.share(r, m); return 2*abs((o*np.exp(-2j*np.pi*np.arange(m)/m)).mean()), o.max()
WRONG = [1-.0523, 1-.0337, 1-.0211, 1-.0131, 1+.0117, 1+.0193, 1+.0311, 1+.0479]
def judge(x, B, lo, hi, top=3):
    """best candidate: rate, swing at it, swing over the highest of 8 wrong rates, line strength (60 Hz whitening), best share"""
    f, o = lines(x, lo, hi, B); c = {}
    for z in o.values():
        for r, s in peaks(f, z, top): c[r] = max(c.get(r, 0), s)
    J = Join(np.asarray(x, float), B); best = None
    for r in c:
        a, m = J.swing(r)
        if best is None or a > best[1]: best = (r, a, m)
    r, a, m = best; q = max(J.swing(r*u)[0] for u in WRONG); i = np.abs(f-r) < 2*SR/len(x); return r, a, a/(q+1e-9), float(max(o[60, 4][i])), m
def unline(x):
    "the sound without its sharp pitch lines"
    n = len(x); w = np.hanning(n)**.25; F = rfft((x-x.mean())*w); p = np.abs(F)**2; bg = median_filter(p, 61, mode="nearest")/np.log(2); b = p > 10*bg; b = np.convolve(b, np.ones(5), "same") > 0; F[b] = 0; return irfft(F, n)
def rest(x, r, B):
    "swing and ratio at r without the lines"
    J = Join(unline(np.asarray(x, float)), B); a = J.swing(r)[0]; return a, a/(max(J.swing(r*u)[0] for u in WRONG)+1e-9)
def judge2(x, B=15000, lo=5000, hi=21000, top=4):
    """the final form: rate, swing, ratio, swing and ratio without lines, passed or not"""
    x = np.asarray(x, float); f, o = lines(x, lo, hi, B); c = sorted({r for z in o.values() for r, _ in peaks(f, z, top)}); J = Join(x, B); K = Join(unline(x), B); best = None
    for r in c:
        a = J.swing(r)[0]
        if a < .03: continue
        b = K.swing(r)[0]
        if b < .03: continue
        qb = b/(max(K.swing(r*u)[0] for u in WRONG)+1e-9)
        if best is None or qb > best[4]: best = (r, a, a/(max(J.swing(r*u)[0] for u in WRONG)+1e-9), b, qb)
    if best is None: return (0., 0., 0., 0., 0., False)
    return (*best, bool(best[2] >= 5 and best[4] >= 5))
