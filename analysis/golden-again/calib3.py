"""calib3.py OUT : second measurement of the filter, from the values of reread.py, on the list and the public names (+42 to +342), with an unsymmetrical part. -> OUT/filter3.npz (nodes, coefficients). Also saves the waves of all records, OUT/waves.npz, for meanwave.py."""
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np; OUT = sys.argv[1]; import date as dt; from date import FIX, KNOWN; from head import find
A, B = -100, 440; X = np.arange(-30, 336, 1/3); P = np.arange(A, B); NF = np.r_[0, .3, .6, .8, .88, np.arange(.92, .9841, .004), 1., 1.01]; fine = np.arange(0, 1.02, .0005)+.00025; TRI = np.array([np.interp(fine, NF, np.eye(len(NF))[i], right=0) for i in range(len(NF))])
g = np.arange(-560, 560.001, .05); C = np.array([np.interp(X[:, None]-P[None], g, sum(np.cos(np.pi*fine[j:j+60]*g[:, None])@t[j:j+60] for j in range(0, len(fine), 60))*.0005) for t in TRI]); Sn = np.array([np.interp(X[:, None]-P[None], g, sum(np.sin(np.pi*fine[j:j+60]*g[:, None])@t[j:j+60] for j in range(0, len(fine), 60))*.0005) for t in TRI[1:]]); BAS = np.r_[C, Sn]
if __name__ == "__main__":
    Z = []; V = []; M = []; hold = np.array([a in FIX for a in P]); val = np.array([FIX.get(a, 0) for a in P], "f8"); m0 = np.load(OUT+"/dates.npz")["M"]
    for f in sorted(glob.glob(OUT+"/fit_*.npz")):
        q = np.load(f); v = np.nan_to_num(q["v"]); y = q["y"].astype("f8"); R = float(q["R"]); p = float(q["p"]); r = int(f[-9:-4])
        for a in m0[m0[:, 0] == r]:
            k = int(a[1])
            if a[3] > 1.3 or k+B > len(v) or k+A < 0: continue
            s = (k+p+a[4]+X)/R*4410; h = s.astype(int); Z.append(y[h]*(1-s+h)+y[h+1]*(s-h)); w = v[k+P].copy(); w[hold] = val[hold]; V.append(w); M.append(a)
    Z = np.array(Z); V = np.array(V); M = np.array(M); np.savez(OUT+"/waves.npz", Z=Z, V=V, M=M); reg = ((X > 46) & (X < 108)) | ((X > 188) & (X < 336)); print("records", len(Z))
    def fit(idx):
        c = None; N = len(BAS)+1
        for it in range(4):
            H = np.eye(N)*1e-3; H[len(C):-1, len(C):-1] += 0; b = np.zeros(N)
            for i in idx: Q = np.c_[(BAS@V[i]).T, np.ones(len(X))]; z = Z[i]; m = z if c is None else Q@c; u = reg & (z > 1.5) & (z < 250) & (m > 1.5) & (m < 250) & (abs(z-m) < 5); H += Q[u].T@Q[u]; b += Q[u].T@z[u]
            c = np.linalg.solve(H, b)
        return c
    def rms(c, idx):
        o = []
        for i in idx: m = np.c_[(BAS@V[i]).T, np.ones(len(X))]@c; u = reg & (Z[i] > 1.5) & (m > 1.5) & (m < 250) & (Z[i] < 250); o.append(np.sqrt(((m-Z[i])[u]**2).mean()))
        return np.median(o)
    I = np.arange(len(Z)); a, b = fit(I[::2]), fit(I[1::2]); print("one half tested on the other: %.3f %.3f" % (rms(a, I[1::2]), rms(b, I[::2]))); c = fit(I); n = len(C)
    print("shift %.2f" % c[-1]); print("even part:", " ".join("%.4f:%.4f" % q for q in zip(NF, c[:n]))); print("uneven part:", " ".join("%.4f:%+.4f" % q for q in zip(NF[1:], c[n:-1]))); np.savez(OUT+"/filter3.npz", c=c, NF=NF)
    m = np.array([np.c_[(BAS@V[i]).T, np.ones(len(X))]@c for i in I]); u = (Z > 1.5) & (Z < 250) & (m > 1.5) & (m < 250); d = np.where(u, Z-m, np.nan); r = np.nanmean(d[:, reg & (u.mean(0) > .9)], 0); print("mean of measured less model at one place over all records: rms %.3f, largest %.2f" % (np.sqrt((r**2).mean()), abs(r).max()))
