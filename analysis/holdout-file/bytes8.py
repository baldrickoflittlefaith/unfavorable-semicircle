"""bytes8.py LETTERS.npz KEY.npy OUT.npz : prediction (a) of P1. The curve through points that may not leave the scale (00 to FF), cut at the scale, at 24 places in the step; miss over all samples, in 1/1000 of full height. The same with the clock wrong by 1 in 1,000. Writes the bytes at the best place."""
import sys, numpy as np
from scipy import sparse
import points2 as p2
A, key, pad, n, m0, fs = p2.A, p2.key, p2.pad, p2.n, p2.m0, p2.fs; S = .957
def fit(y, ph, it=80):
    B = p2.basis("sinc", ph); BT = B.T.tocsr(); B = B.tocsr(); h = p2.r/fs; lo, hi = -S, S*127/128; v = np.clip(BT@y*h, lo, hi); u = v.copy(); t = 1.
    for _ in range(it):
        c = np.clip(B@u, -S, S); raw = B@u; e = y-c; e[(raw > S) & (y > .9)] = 0; e[(raw < -S) & (y < -.9)] = 0; w = np.clip(u+1.0*h*(BT@e), lo, hi); t2 = (1+np.sqrt(1+4*t*t))/2; u = w+(t-1)/t2*(w-v); v, t = w, t2
    c = np.clip(B@v, -S, S); d = c-y; s = B@v; d[(s > S*.98) & (y > .9)] = 0; d[(s < -S*.98) & (y < -.9)] = 0; return v[p2.H:p2.H+5000], 1e3*np.sqrt(np.mean(d**2))
if __name__ == "__main__":
    out = np.zeros((len(key), 5000)); P = np.zeros(len(key)); print("sign: lowest miss at place (1/24 step), median of the places; clock wrong by 1/1000: lowest")
    for g in sorted(key):
        y = A[g][pad+m0:pad+n-m0]; M = [fit(y, k*fs/p2.r/24, 40)[1] for k in range(24)]; k = int(np.argmin(M)); q = p2.r; p2.r = q*1.001; w = min(fit(y, j*fs/q/24, 40)[1] for j in range(0, 24, 4)); p2.r = q
        fine = [(fit(y, (k+f)*fs/p2.r/24, 40)[1], k+f) for f in (-.6, -.4, -.2, 0, .2, .4, .6)]; m, kk = min(fine); v, m = fit(y, kk*fs/p2.r/24, 200); out[g] = v/S*128+128; P[g] = kk
        print("%-4r %.1f at %.1f   median %.1f   wrong clock %.1f" % (key[g], m, kk, np.median(M), w), flush=True)
    np.savez(sys.argv[3], b=out, place=P)
