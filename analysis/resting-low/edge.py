"""edge.py : step 1, the highest pitch before a sudden fall, in each soundtrack that rests low. Run: PYTHON -B edge.py > edge.txt"""
from lib import *
from scipy.signal import welch
def edge(x, lo, hi, res):
    n = int(FS/res); f, q = welch(x, FS, "hann", n, n//2); d = 10*np.log10(q+1e-17); c = np.r_[0, np.cumsum(d)]; df = f[1]
    m = lambda a, b: (c[(b/df).astype(int)+1]-c[(a/df).astype(int)])/((b/df).astype(int)+1-(a/df).astype(int))
    g = np.arange(lo, hi, df); u = m(g*.965, g*.99); v = m(g*1.01, g*1.035); s = u-v; i = s.argmax(); p = g[i]; h = (u[i]+v[i])/2
    k = np.arange(int(p*.985/df), int(p*1.015/df)+1); w = np.convolve(d, np.ones(3)/3, "same")[k]; j = np.flatnonzero((w[:-1] > h) & (w[1:] <= h)); e = f[k[j[len(j)//2]]] if len(j) else p
    o = np.abs(np.log(g/p)) > .08; r = s[o].argmax(); return e, s[i], g[o][r], s[o][r]
W = {"CLEAN": [(10, 11, 3125), (42.5, 42, 781), (170, 165, 195), (670, 320, 100)], "GOLDEN": [(a, 240, 0) for a in (300, 1000, 1745, 4000, 7000, 10000, 13000, 16000, 19000)], "HULL": [(a, 4, 0) for a in (.2, 4, 8, 12, 16)], "BROAD": [(a, 60, 0) for a in (95, 697, 1298, 1500, 1900, 2200, 2501, 3103)], "CRIMP-R": [(a, 5, 0) for a in (1, 8, 24, 29, 42, 50, 60, 76)], "FOLD": [(0, 4, 0), (4, 8, 0), (12, 8, 0), (20, 5, 0), (27, 5, 0), (32, 5, 0)], "CRIMP": [(a, 5, 0) for a in (1, 8, 24, 29, 42, 50, 60, 76)], "LOYAL": [(a, 60, 0) for a in (64, 471, 877, 1283, 1689, 2096)], "DIAGONAL": [(a, 20, 0) for a in (20, 45, 85, 125, 165, 185)]}
if __name__ == "__main__":
    for n, w in W.items():
        for a, d, r in w:
            x = read(n, a, d)
            for lo, hi, res in ((25, 400, .25), (400, 16000, 2)):
                if d < 20 and lo < 100: continue
                e, s, g, t = edge(x, lo, hi, res); print("%-9s %6.1f s +%3.0f  %5d to %5d Hz: fall %5.1f dB at %9.2f Hz, /0.4773 = %9.1f; next %5.1f dB at %7.1f%s" % (n, a, d, lo, hi, s, e, e/.4773, t, g, "   known rate %d: factor %.4f" % (r, e/r) if r else ""), flush=True)
