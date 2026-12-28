"""calib2.py OUT : the joining filter, volume and shift, measured on the public name, number and channel of AppReadiness (160 known bytes in a row, up to 248). -> OUT/filter.npz (frequencies, response, shift). Halves: fitted on every second head, tested on the others."""
import sys, os, glob, uuid; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np, head as hd; from place_t import KNOWN
OUT = sys.argv[1]; A, B = 183, 343; T = KNOWN; X = np.arange(A+8, B-8, 1/3); FAR = np.r_[np.arange(A-90, A), np.arange(B, B+90)]
NF = np.r_[0, .3, .6, .8, .88, .92, np.arange(.935, 1.0601, .0125)]      # nodes of the response, in units of half the values' rate
fine = np.arange(0, 1.0726, .0005)+.00025; TRI = np.array([np.interp(fine, NF, np.eye(len(NF))[i], right=0) for i in range(len(NF))])
def basis(d): # d: distances -> (nodes, *d.shape)
    g = np.arange(-260, 260.001, .05); K = np.array([(np.cos(np.pi*np.outer(g, fine))*t).sum(1)*.0005 for t in TRI]); return [np.interp(d, g, k) for k in K]
D1 = X[:, None]-np.arange(A, B)[None]; D2 = X[:, None]-FAR[None]; K1 = basis(D1); K2 = basis(D2); M1 = np.array([k@T for k in K1]).T
rows = []
for f in sorted(glob.glob(OUT+"/new_*.npz")):
    q = np.load(f); v = np.nan_to_num(q["v"], nan=0.); y = q["y"].astype("f8"); R = float(q["R"]); p = float(q["p"])
    for k, _ in hd.find(q["v"]):
        if k+B+95 > len(v) or k < 100: continue
        w = v[k+A:k+B]
        if np.sqrt(((w-T)**2).mean()) > 5: continue
        best = None
        for dp in np.arange(-.12, .121, .02):
            s = (k+p+dp+X)/R*4410; h = s.astype(int); z = y[h]*(1-s+h)+y[h+1]*(s-h); m = hd.kernel(D1)@T+hd.kernel(D2)@v[k+FAR]; c = np.polyfit(m, z, 1); e = ((np.polyval(c, m)-z)**2).mean()
            if best is None or e < best[0]: best = (e, dp, z)
        rows.append((best[2], np.array([kk@v[k+FAR] for kk in K2]).T, best[1], best[0]))
print("heads used %d; old filter: rms median %.3f; shift of the start median %.2f, spread %.2f" % (len(rows), np.sqrt(np.median([r[3] for r in rows])), np.median([r[2] for r in rows]), np.std([r[2] for r in rows])))
def good(Q, z, c): m = z if c is None else Q@c; return (z > 1.5) & (z < 250) & (m > 1.5) & (m < 250) & (np.abs(m-z) < 6)      # where the wave was cut off at 0 or 255 it says nothing
def fit(rs):
    N = len(NF)+1; c = None
    for _ in range(5):
        H = np.eye(N)*1e-3; b = np.zeros(N)
        for z, m2, _, _ in rs: Q = np.c_[M1+m2, np.ones(len(X))]; u = good(Q, z, c); H += Q[u].T@Q[u]; b += Q[u].T@z[u]
        c = np.linalg.solve(H, b)
    return c
def rms(c, rs): return np.array([np.sqrt(((Q@c-z)[(z > 1.5) & (Q@c > 1.5) & (Q@c < 250)]**2).mean()) for z, m2, _, _ in rs for Q in [np.c_[M1+m2, np.ones(len(X))]]])
a, b = rows[::2], rows[1::2]; ca, cb = fit(a), fit(b); print("fitted on one half, tested on the other: %.3f and %.3f" % (np.median(rms(ca, b)), np.median(rms(cb, a)))); c = fit(rows)
print("shift %.2f (halves %.2f %.2f)" % (c[-1], ca[-1], cb[-1])); print("response:", " ".join("%.4f:%.3f" % (f, r) for f, r in zip(NF, c))); print("halves differ at most by %.4f below 0.95 and %.3f above" % (abs(ca-cb)[:-1][NF < .95].max(), abs(ca-cb)[:-1][NF >= .95].max()))
g = np.arange(-260, 260.001, .05); K = sum(ci*np.array([(np.cos(np.pi*gi*fine)*t).sum()*.0005 for gi in g]) for ci, t in zip(c, TRI)); np.savez(OUT+"/filter.npz", g=g, K=K, shift=c[-1])
# height of single known bytes over 170: is the volume the same at large values?
mean = np.mean([z-(m2@c[:-1]) for z, m2, _, _ in rows], 0); mod = M1@c[:-1]+c[-1]; i = np.flatnonzero(mod > 170); print('greatest heights measured, percentiles 50 and 99 of the largest of each record: %.1f %.1f' % tuple(np.percentile([r[0].max() for r in rows], [50, 99]))); print('model there:', mod[i].round(0)); print("places over 170 on the known stretch: measured less model, mean %.2f, by place %s" % ((mean-mod)[i].mean(), (mean-mod)[i].round(1)))
