"""Detectors of CHECKS.txt. measure(x, FS) -> list of (point rate, how read, dict of values). x: one channel."""
import numpy as np, ctypes as C, os
from scipy.ndimage import median_filter, uniform_filter1d
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); L = None
def lib(so):
    global L; L = C.CDLL(so); f = np.ctypeslib.ndpointer(np.float32, flags="C"); u = np.ctypeslib.ndpointer(np.uint8, flags="C"); L.search.argtypes = [C.c_int, f, f, C.c_long, C.c_float, C.c_int, C.c_int, C.c_float, u, f]
def fit(z, kind=0, sig=120., B=32):
    z = np.ascontiguousarray(z, np.float32); o = np.zeros(len(z), np.uint8); f = np.zeros(len(z), np.float32); L.search(kind, z, np.ones(len(z), np.float32), len(z), sig, B, 0, 0., o, f); return o, float(np.sqrt(np.minimum((f[50:]-z[50:])**2, 500**2).mean()))
USUAL = [650, 1000, 1500, 2000, 4000, 5000, 6000, 8000, 11025, 12000, 16000, 22050, 24000, 32000]
def lines(x, FS):
    """steady corner rates: power of the second difference, its lines from 100 Hz to 8,000 over 40 times the surroundings; the highest common base is left to the point tests"""
    n = min(len(x), FS*60); x = x[:n].astype(float); q = np.abs(np.diff(x, 2)); q = np.minimum(q, 8*np.mean(q)+1e-12); q = (q-q.mean())*np.hanning(len(q)); p = np.abs(np.fft.rfft(q, 1 << int(np.ceil(np.log2(len(q))))+1))**2
    f = np.arange(len(p))*FS/(2*(len(p)-1)); s = p/(median_filter(p, 401)+1e-30); s[(f < 100) | (f > 8000)] = 0; o = []
    for k in np.argsort(-s)[:4000]:
        if s[k] < 40 or len(o) == 6: break
        if all(abs(f[k]-a) > 1 for a, _ in o): o.append((float(f[k]), float(s[k])))
    return o
def edge(x, FS):
    b = x[:len(x)//4096*4096].reshape(-1, 4096); s = np.log10((np.abs(np.fft.rfft((b-b.mean(1, keepdims=True))*np.hanning(4096), axis=1))**2).mean(0)+1e-12)*10; f = np.arange(2049)*FS/4096; best = (0, 0)
    for k in range(25, 1950):
        w = max(3, k//20); d = np.median(s[k-w:k])-np.median(s[k+w//2:k+w//2+w*3])
        if d > best[0]: best = (d, f[k])
    return best
def read(x, FS, r, ph):
    t = (np.arange(int((len(x)-2)*r/FS)-1)+ph)*FS/r; k = t.astype(int); a = t-k; return x[k]*(1-a)+x[k+1]*a
def phase(x, FS, r):
    """place of the corners in one step, 0 to 1"""
    n = min(len(x)-2, FS*60); q = np.abs(np.diff(x[:n+2], 2)); t = np.arange(1, n+1)*r/FS; return float((np.angle((q*np.exp(2j*np.pi*t)).sum())/(2*np.pi)) % 1)
def V(p, B=32):
    a, b = np.percentile(p, [.2, 99.8]); 
    if b-a < 1e-4: return 0., 0., 9.
    z = (p-(a+b)/2)/(b-a)*4095; n = 4000; st = np.linspace(0, max(len(z)-n, 0), 8).astype(int) if len(z) > n else [0]; P = [z[s:s+n] for s in st]; P = [q for q in P if q.std() > 100]
    if not P: return 0., 0., 9.
    g = min((.8, 1, 1.25), key=lambda g: fit(P[0]*g, B=B)[1]/g); v = []; e = []
    for q in (P[1:] or P):
        q = q*g; f = fit(q, B=B)[1]; r = fit(q[::-1], B=B)[1]; v.append(np.log2(r/f)); e.append(f/40.96/g)
    return float(np.median(v)), float(min(np.median(v[::2]), np.median(v[1::2] or v), key=abs)), float(np.median(e))
def S(p):
    a, b = np.percentile(p, [.2, 99.8]); d = np.abs(np.diff(p))/(b-a+1e-9); return float(((d > .64) & (d < .72)).sum()/(((d > .74) & (d < .82)).sum()+3)), int((d > .64).sum())
def Dj(p):
    a, b = np.percentile(p, [.2, 99.8]); d = np.abs(np.diff(p))/(b-a+1e-9); return float((d > .85).sum()/(((d > .55) & (d < .75)).sum()+3))
def G(x, FS):
    n = min(len(x), FS*120); i = max(0, (len(x)-n)//2); y = x[i:i+n].astype(float); y = y-y.mean(); m = 1 << int(np.ceil(np.log2(2*n))); F = np.fft.rfft(y, m); ac = np.fft.irfft(np.abs(F)**2, m)[:min(n//4, FS//2)]/((y**2).sum()+1e-9); lo = 100
    if len(ac) < lo+10: return 0., 0., 0, 0.
    pk = [k for k in range(lo, len(ac)-1) if ac[k] > ac[k-1] and ac[k] >= ac[k+1]]
    if not pk: return 0., 0., 0, 0.
    mx = max(ac[k] for k in pk); best = (0., 0., 0, 0.)
    if mx < .25: return 0., 0., 0, float(mx)
    for P in [k for k in pk if ac[k] > .8*mx][:3]:
        k = np.arange(1, 9); q = [int(j*P) for j in k if j*P < len(ac)-3]; w = [(np.argmax(ac[c-3:c+4])+c-3) for c in q]; Pf = float(np.polyfit(k[:len(q)], w, 1)[0]) if len(q) > 1 else float(P); d = y[:-int(round(Pf))]-y[int(round(Pf)):]; u = max(3, int(Pf/16)); D = uniform_filter1d(d*d, u); E = uniform_filter1d(y[:len(d)]**2, int(Pf))+(y**2).mean()*.01; z = D/E
        held = z < .1; run = np.zeros(len(z), int); c = 0; out = []
        hc = np.cumsum(~held); W = int(1.2*Pf); on = np.flatnonzero((~held[W:]) & held[W-1:-1])+W
        on = [o for o in on if hc[o-1]-hc[o-W] <= W*.02]
        if len(on) >= 10:
            r = max(abs(np.exp(2j*np.pi*np.array(on)/pp).mean()) for pp in Pf*(1+np.linspace(-2e-3, 2e-3, 401))); r = float(np.sqrt(max(0, (r*r-3/len(on))))) ; 
            if r > best[0]: best = (r, Pf, len(on), float(ac[P]))
        elif best[2] == 0: best = (0., Pf, len(on), float(ac[P]))
    return best
T = {}
def laws():
    b = np.arange(256); u = 255-b; m = (((u & 15) << 3)+132) << ((u >> 4) & 7); ul = np.where(u & 128, 132-m, m-132)/32768.; q = b ^ 85; s = (q >> 4) & 7; k = (q & 15) << 4; al = np.where(s == 0, k+8, np.where(s == 1, k+264, (k+264) << np.maximum(s-1, 0))); al = np.where(q & 128, al, -al)/32768.
    return dict(plain=(b-127.5)/128, ulaw=ul, alaw=al, float=np.r_[-np.ones(64), np.zeros(128), np.ones(64)])
LAW = laws()
def heights(p):
    a = np.percentile(np.abs(p), 99.9)
    if a < 1e-4: return "-", 0.
    p = p/a; e = np.linspace(-1.6, 1.6, 129); c = np.histogram(np.clip(p, -1.59, 1.59), e)[0]; n = c.sum(); m = (e[1:]+e[:-1])/2; w = e[1]-e[0]; o = {}
    def ll(q): q = q/q.sum()*.98+.02/len(m); return float((c*np.log2(q)).sum()/n)
    s = p.std(); ref = max([ll(np.exp(-m**2/2/(s*g)**2)) for g in (.7, .85, 1, 1.15)]+[ll(np.exp(-abs(m)/(s*g/1.414))) for g in (.7, .85, 1, 1.15)])
    for k, l in LAW.items(): o[k] = max(ll(sum(np.exp(-(m-g*v)**2/2/z**2) for v in l)) for g in (.6, .7, .8, .9, 1., 1.1) for z in (.03, .06, .1, .16))-ref
    k = max(o, key=o.get); return k, float(o[k])
def comb(p):
    p = p[::max(1, len(p)//20000)]
    a, b = np.percentile(p, [.05, 99.95]); q = (p-(a+b)/2)/((b-a)/2+1e-9); n = 0; best = {"ulaw": (0, 0), "alaw": (0, 0)}
    def c(x, d): return abs(np.exp(2j*np.pi*x/d).mean()) if len(x) > 60 else 0
    out = {}
    for law, off in (("ulaw", 132), ("alaw", 0)):
        s = []
        for g in np.linspace(.8, 1.02, 221):
            y = np.abs(q)*g*32768+off; A = y[(y > 16384*1.02) & (y < 32768)]; B = y[(y > 8192*1.02) & (y < 16384*.98)]; s.append((min(c(A, 1024), c(B, 512)), max(c(A, 1024*f) if False else min(c(A, 1024*f), c(B, 512*f)) for f in (.73, .87, 1.17, 1.31)))) 
        s = np.array(s); out[law] = float(s[:, 0].max()-s[:, 1].max())
    k = max(out, key=out.get); return k, out[k]
def one(p, dov=True):
    d = p-p.mean(); r1 = float((d[1:]*d[:-1]).mean()/(d.var()+1e-12)); v = V(p, 16) if dov and r1 > .3 else (0., 0., 9.); s = S(p); h = heights(p); c = comb(p); return dict(D=Dj(p), V=v[0], V2=v[1], err=v[2], S=s[0], nS=s[1], law=h[0], H=h[1], claw=c[0], L=c[1], r1=r1)
def measure(x, FS, extra=()):
    x = x.astype(float)/32768; out = []; g = G(x, FS); e = edge(x, FS); ln = lines(x, FS); R = [(float(FS), "all", 0.)]
    for r, s in ln[:3]: R.append((r, "corner", phase(x, FS, r)))
    if e[0] > 15:
        for u in USUAL:
            if abs(2*e[1]/u-1) < .06: R += [(float(u), "edge", ph) for ph in (0., .25, .5, .75)]
    for r in extra: R.append((float(r), "given", phase(x, FS, r)))
    for r, how, ph in R:
        p = x if how == "all" else read(x, FS, r, ph)
        if len(p) < 1500: continue
        if len(p) > 200000: p = p[(len(p)-200000)//2:][:200000]
        out.append((r, how, dict(one(p, how != 'all' or len(R) == 1), ph=ph)))
    return dict(G=g[0], P=g[1], nG=g[2], ac=g[3], edge=e, lines=ln), out
def spec(x, FS):
    """level in dB in 60 steps of pitch from 400 Hz to 15 kHz, mean taken off"""
    k = np.flatnonzero(abs(x) > 1e-3); 
    if len(k) < 9000: return np.zeros(60)
    b = x[k[0]:k[-1]+1]; b = b[:len(b)//4096*4096].reshape(-1, 4096); s = (np.abs(np.fft.rfft(b*np.hanning(4096), axis=1))**2).mean(0); f = np.arange(2049)*FS/4096; e = np.geomspace(400, 15000, 61); d = np.array([10*np.log10(s[(f >= a) & (f < c)].mean()+1e-15) for a, c in zip(e[:-1], e[1:])]); return d-d.mean()
def P(x, FS): return float(abs(spec(x, FS)-np.load(H+"/vox_spectrum.npy")).mean())
