"""short_read.py : the unmatched sounds of CLEAN 0 (5:58) and CLEAN 2 (4:45), value by value, no text assumed. Run: PYTHON -B short_read.py"""
from lib import *
from read_first_try import kern
from scipy.optimize import nnls
CUT = .9545
def solve(x, s, rate, a, b, p=0., gain=1.0058, h0=-.8, per=6, it=4, lam=2e-2, W=40, prior=None):
    """Values a to b-1 counted from second s at rate a second. Values may not be negative. lam pulls weakly to the line end 11."""
    lo, hi = a-6, b+6; u = lo+(np.arange((hi-lo)*per)+.5)/per; y = (np.interp((s+(u-p)/rate)*FS, np.arange(len(x)), x)-h0)/gain+128; k = np.arange(a, b); A = kern(u[:, None]-k[None], CUT, 0.); out = 128*(kern(u[:, None]-np.arange(a-200, a)[None], CUT, 0.).sum(1)*(a <= 0)); y = y-out; fl = y+out < .8; use = ~fl; M = b-a
    for _ in range(it):
        B = A[use]; L = np.linalg.cholesky(B.T@B+lam*np.eye(M)); v = nnls(L.T, np.linalg.solve(L, B.T@y[use]+lam*(11. if prior is None else prior)), maxiter=80*M)[0]; m = A@v; new = ~fl | (m+out > y+out+.3)
        if (new == use).all(): break
        use = new
    d = np.where(fl, np.maximum(m-y, 0), m-y)[8*per:-14*per]; return v, np.sqrt((d**2).mean())
def show(v):
    return "".join(chr(int(round(t))) if 32 <= round(t) < 127 else "\\n" if abs(t-10) < 4.5 else "." for t in v)
if __name__ == "__main__":
    for n, s, e in ((0, 357.88551, 362.1777), (2, 285.49426, 320.09376)):
        x = left(video(n), s-1, e+1); r = []
        for rate in (100, 150, 195, 200, 250, 300, 400):
            for p in np.arange(-.5, .5, .1): r.append((solve(x, 1., rate, 0, 160, p, it=2)[1], rate, round(p, 2)))
        best = {}
        for q in sorted(r): best.setdefault(q[1], q)
        print("CLEAN %d: misfit by rate" % n, "; ".join("%d: %.2f (start %.1f)" % (k, best[k][0], best[k][2]) for k in sorted(best)), "| length %.2f values at 200" % ((e-s)*200))
        rate = 200; p = min((solve(x, 1., rate, 0, 200, p)[1], p) for p in np.arange(best[200][2]-.08, best[200][2]+.09, .02))[1]; N = int(round((e-s)*rate)); N = min(N, 860); v, m = solve(x, 1., rate, 0, N, p); print("start %.2f, misfit %.2f" % (p, m))
        for i in range(0, N, 24): print("%4d " % i+" ".join("%5.1f" % t for t in v[i:i+24]))
        print(show(v))
