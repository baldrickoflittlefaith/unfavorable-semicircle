"""straight.py SOUND T0 T1 OUT.npz [Hz lo hi [slowest fastest slide]] : the course p(t) of the falling layer: p' = k0 + k1 (t - middle) + k2 (t-middle)^2, the best agreement of the straightened picture with itself 1 to 20 s later. Saves the straightened picture (96 rows an octave, 20 a second)."""
import sys, numpy as np; from snd import *; import search; from scipy.ndimage import uniform_filter1d as uf, gaussian_filter1d as gf; from scipy.optimize import minimize
HOP = search.HOP = 20; PER = 96
def move(o, p):
    """row r of the result at time t = row r - p(t) of the picture (p in rows, + = the sound has fallen by p); outside: nan"""
    n, m = o.shape; ex = int(np.ceil(max(p.max(), 0)-min(p.min(), 0)))+1; b = min(p.min(), 0); R = np.full((n+ex, m), np.nan, "f4")
    for t in range(m): r = np.arange(n+ex)-(p[t]-b); r = r+0; i = np.floor(r).astype(int); g = r-i; ok = (i >= 0) & (i < n-1); R[ok, t] = o[i[ok], t]*(1-g[ok])+o[i[ok]+1, t]*g[ok]
    return R
def agree(R, lags):
    M = np.isfinite(R); X = np.where(M, R, 0); s = []
    for d in lags: a, b, w = X[:, :-d], X[:, d:], M[:, :-d] & M[:, d:]; s.append((a*b).sum()/np.sqrt((a*a*w).sum()*(b*b*w).sum()))
    return np.mean(s)
def course(t, q): u = t-t.mean(); return (q[0]*u+q[1]*u**2/2/50+q[2]*u**3/3/2500)
if __name__ == "__main__":
    a = np.load(sys.argv[1]).astype(float) if sys.argv[1].endswith("npy") else read(sys.argv[1]); T0, T1 = float(sys.argv[2]), float(sys.argv[3]); lo, hi = [float(v) for v in sys.argv[5:7]] if len(sys.argv) > 6 else (100., 760.); n = int(PER*np.log2(hi/lo)); x = a[int(T0*SR):int(T1*SR)]; o = search.cq(x, lo, n, 16384, PER); t = T0+np.arange(o.shape[1])/HOP+8192/SR
    o = o-uf(o, 65, axis=0); o = np.clip(o, 0, None); o -= o.mean(0); q = gf(o, 1.5, axis=0); lags = [20, 40, 80, 130, 200, 300, 400]
    f = lambda v, l=lags: -agree(move(q, course(t, v)*PER/12), l); best = min((f([k, k1, 0], lags[:4]), k, k1) for k in np.arange(float(sys.argv[7]) if len(sys.argv) > 7 else .18, float(sys.argv[8]) if len(sys.argv) > 8 else .27, .01) for k1 in np.arange(-.03, .061, .015)); r = minimize(f, [best[1], best[2], 0], method="Nelder-Mead", options=dict(initial_simplex=[[best[1], best[2], 0], [best[1]+.004, best[2], 0], [best[1], best[2]+.01, 0], [best[1], best[2], .01]], maxiter=70)); v = r.x; p = course(t, v)
    print("self-agreement %.3f (no slide %.3f; slide the other way %.3f) | falls by %.4f st/s at %.0f s, %.4f at %.0f s, %.4f at %.0f s; in all %.2f st from %.0f to %.0f s" % (-r.fun, -f([0, 0, 0]), -f([-v[0], -v[1], -v[2]]), np.gradient(p, t)[5], t[5], np.gradient(p, t)[len(t)//2], t[len(t)//2], np.gradient(p, t)[-5], t[-5], p[-1]-p[0], t[0], t[-1])); print("  course: "+"  ".join("%.0f s %+.2f" % (s, np.interp(s, t, p)) for s in range(int(T0)+2, int(T1), 10)))
    np.savez_compressed(sys.argv[4], t=t, p=p, v=v, o=o, lo=lo, PER=PER)
