"""width.py VDIR: likeness at every distance in single values, resting groups left out. P7 and part 3 of CHECKS.txt."""
import sys, numpy as np, scipy.fft as sf, scipy.ndimage as nd
from kind import groups, V, R
def ac(x, w, m):
    """likeness at distance 0..m, only pairs where both weights are 1"""
    n = len(x); N = sf.next_fast_len(n+m+1); x = (x-x[w > 0].mean())*w; f = lambda a: sf.rfft(a, N); X, W, Q = f(x), f(w), f(x*x); c = lambda A, B: sf.irfft(np.conj(A)*B, N)[:m+1]
    n2 = np.maximum(c(W, W), 1); d = c(X, X)/n2; e = (c(Q, W)+c(W, Q))/2/n2; return d/np.maximum(e, 1), n2   # normal likeness of the pairs
def peaks(r, k=12, lo=40, wid=81):
    d = r-nd.median_filter(r, wid); s = 1.4826*np.median(np.abs(d[lo:])); z = d/s; z[:lo] = -9; o = []
    for _ in range(k): i = int(z.argmax()); o.append((i, round(float(r[i]), 3), round(float(z[i]), 1))); z[max(0, i-4):i+5] = -9
    return o
if __name__ == "__main__":
    for nm in ("SLIM0", "SLIM1"):
        p, G = groups(nm); w = np.repeat((np.abs(G-R).max(1) >= 12).astype(float), 4); x = G.ravel(); r, _ = ac(x, w, 32768); print("\n"+nm, "likeness at 1 to 16:", r[1:17].round(3).tolist()); print(" bump at 4, 8, 12:", [round(float(r[k]-(r[k-1]+r[k+1])/2), 3) for k in (4, 8, 12)])
        n = len(x)//2
        for t, a, b in (("whole", 0, 2*n), ("first half", 0, n), ("second half", n, 2*n)): print(" ", t, peaks(ac(x[a:b], w[a:b], 32768)[0]))
        g = np.random.default_rng(1); q = g.permutation(len(x)//256); print("  luck", peaks(ac(x[:len(q)*256].reshape(-1, 256)[q].ravel(), w[:len(q)*256].reshape(-1, 256)[q].ravel(), 32768)[0], 4))
