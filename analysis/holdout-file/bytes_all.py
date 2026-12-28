"""bytes_all.py LETTERS.npz KEY.npy KERNEL.npy OUT.npz : with the measured curve, the points of all 34 characters. The place is searched for each character; also at half a step beside it and with the clock 1/1000 wrong (luck)."""
import sys; av = sys.argv; sys.argv = av[:3]+["sinc", "20"]
import numpy as np, kernel as K
A, key, pad, n, m0, fs, S, H = K.A, K.key, K.pad, K.n, K.m0, K.fs, K.S, K.H; k = np.load(av[3]); out = np.zeros((len(key), 5000)); P = []; st = fs/5000/24; h0 = K.h
def f(y, p, it): return K.fitv(y, K.matrix(k, p*st), np.zeros(5000+4*H+10), it)
for g in sorted(key):
    y = A[g][pad+m0:pad+n-m0]; c = [f(y, p, 15)[1] for p in range(0, 24, 2)]; j = int(np.argmin(c))*2; c2 = {p: f(y, p, 25)[1] for p in (j-1, j-.5, j, j+.5, j+1)}; p = min(c2, key=c2.get); c3 = {q: f(y, q, 40)[1] for q in (p-.25, p, p+.25)}; p = min(c3, key=c3.get)
    v, m = f(y, p, 400); half = f(y, p+12, 100)[1]; K.h = h0*1.001; bad = f(y, p, 100)[1]; K.h = h0; out[g] = v[H:H+5000]/S*128+128; P.append(p); print("%-4r miss %.1f at %.2f/24; half a step beside %.1f; clock 1/1000 wrong %.1f" % (key[g], m, p, half, bad), flush=True)
np.savez(av[4], b=out, place=P)
