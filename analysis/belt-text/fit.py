"""fit.py : one scale for a list of heights, from the histogram only (step 1b). Classes of text, flat inside, blurred by the error; 2% anywhere."""
import numpy as np
from scipy.stats import norm
C = [("zero", 0, 0), ("blank", 32, 32), ("digits", 48, 57), ("capitals", 65, 90), ("small", 97, 122), ("signs", 33, 47), ("signs2", 58, 64), ("signs3", 91, 96)]
NOT = [("1-31", 1, 31), ("123-127", 123, 127), ("below", -128, -1)]
SC = np.exp(np.linspace(np.log(50), np.log(320), 201)); SG = (.02, .035, .05, .07); OF = np.arange(-.06, .061, .02)
def shape(h, S, sg, cl):
    e = np.linspace(-1.3, 1.6, 291)[:-1]; m = e+.005; return np.array([np.mean([norm.pdf(m, k/S, sg) for k in range(a, b+1)], 0) for _, a, b in cl]), m
_c = {}
def table(S, sg, full):
    k = (S, sg, full)
    if k not in _c: _c[k] = shape(None, S, sg, C+NOT if full else C)[0]
    return _c[k]
def em(H, n, P, free=.02, it=60):
    w = np.ones(len(P))/len(P); u = free/2.9
    for _ in range(it): d = (1-free)*(w@P)+u; w = w*(P@(H/d))*(1-free)/n; w /= w.sum()
    return w, float((H*np.log((1-free)*(w@P)+u)).sum()/n)
def fit(h):
    """h: heights over their 99% height. Gives best scale (steps at 1), its gain for a value over the middle scale, shares of the classes, shares outside text, error, offset"""
    e = np.linspace(-1.3, 1.6, 291); n = len(h); L = np.full(len(SC), -99.); K = [None]*len(SC)
    for of in OF:
        H = np.histogram(h-of, e)[0].astype(float)
        for sg in SG:
            for i, S in enumerate(SC):
                l = em(H, n, table(S, sg, 0), it=15)[1]
                if l > L[i]: L[i] = l; K[i] = (sg, of)
    i = int(L.argmax()); sg, of = K[i]; H = np.histogram(h-of, e)[0].astype(float); w, l = em(H, n, table(SC[i], sg, 1), it=400); b = np.abs(np.log(SC/SC[i])) > .06
    return dict(S=float(SC[i]), gain=float(L[i]-np.median(L)), next=float(L[i]-L[b].max()), logl=float(L[i]), sg=sg, of=float(of), w={c[0]: round(float(q), 3) for c, q in zip(C+NOT, w)}, out=float(w[len(C):].sum()), L=L)
def line(f): w = f["w"]; return f"scale {f['S']:.0f} error {f['sg']*f['S']:.1f} zero at {f['of']*f['S']:+.1f} | log fit {f['logl']:.3f}, over the middle scale {f['gain']:.3f}, over the next peak {f['next']:.3f} | zero {w['zero']:.2f} blank {w['blank']:.2f} digits {w['digits']:.2f} capitals {w['capitals']:.2f} small {w['small']:.2f} signs {w['signs']+w['signs2']+w['signs3']:.2f} | outside text: 1-31 {w['1-31']:.3f}, 123-127 {w['123-127']:.3f}, below {w['below']:.3f}"
