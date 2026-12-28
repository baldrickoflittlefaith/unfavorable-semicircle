"""kernel.py LETTERS.npz KEY.npy : by which curve were the points joined? Alternates between the points (held inside the scale) and the joining curve itself (free, a knot every 1/8 step from -6 to +6)."""
import sys, numpy as np
from scipy import sparse
import points2 as p2
A, key, pad, n, m0, fs = p2.A, p2.key, p2.pad, p2.n, p2.m0, p2.fs; S = .957; H = int(sys.argv[4]) if len(sys.argv) > 4 else 6; Q = 8; KN = 2*H*Q+1; h = 5000/fs
def design(ph):
    t = (np.arange(m0, n-m0)-ph)*h; i = np.floor(t).astype(int); return t, i
def matrix(k, ph):
    t, i = design(ph); f = t-i; W = []; C = []
    for o in range(-H+1, H+1): u = (f-o+H)*Q; j = np.clip(np.floor(u).astype(int), 0, KN-2); a = u-j; W.append(k[j]*(1-a)+k[j+1]*a); C.append(i+o+H)
    R = np.arange(len(t)); return sparse.csr_matrix((np.concatenate(W), (np.tile(R, 2*H), np.concatenate(C))), shape=(len(t), 5000+4*H+10))
def fitv(y, B, v, it=60):
    BT = B.T.tocsr(); L = 1/(np.abs(B).sum(1).max()*np.abs(BT).sum(1).max()); u = v.copy(); t = 1.; lo, hi = -S, S*127/128
    for _ in range(it): raw = B@u; e = y-np.clip(raw, -S, S); e[(raw > S*.97) & (y > .88)] = 0; e[(raw < -S*.97) & (y < -.88)] = 0; w = np.clip(u+1.8*L*(BT@e), lo, hi); t2 = (1+np.sqrt(1+4*t*t))/2; u = w+(t-1)/t2*(w-v); v, t = w, t2
    raw = B@v; e = y-np.clip(raw, -S, S); e[(raw > S*.97) & (y > .88)] = 0; e[(raw < -S*.97) & (y < -.88)] = 0; return v, 1e3*np.sqrt(np.mean(e**2))
def fitk(y, v, ph):
    t, i = design(ph); f = t-i; m = np.abs(y) < .88; R = []; C = []; W = []; r = np.flatnonzero(m)
    for o in range(-H+1, H+1): u = (f[m]-o+H)*Q; j = np.clip(np.floor(u).astype(int), 0, KN-2); a = u-j; x = v[i[m]+o+H]; R += [np.arange(len(r))]*2; C += [j, j+1]; W += [x*(1-a), x*a]
    D = sparse.csr_matrix((np.concatenate(W), (np.concatenate(R), np.concatenate(C))), shape=(len(r), KN)); return (D.T@D).toarray(), D.T@y[m]
K0 = {"sinc": np.sinc((np.arange(KN)-H*Q)/Q)*np.cos(np.pi*(np.arange(KN)-H*Q)/Q/2/(H+.01))**2, "line": np.clip(1-abs(np.arange(KN)-H*Q)/Q, 0, None)}
if __name__ == "__main__":
    NM = sys.argv[3] if len(sys.argv) > 3 else "sinc line"
    G = [2, 5, 15, 4, 16, 3]; pl = dict(zip([2, 5, 15, 4, 16, 3], [.8, 14.6, 8., 11., 13., 1.]))
    for nm, k in [(a, K0[a]) for a in NM.split()]:
        k = k.copy(); V = {g: np.zeros(5000+4*H+10) for g in G}
        for it in range(int(sys.argv[5]) if len(sys.argv) > 5 else 8):
            M = []; DD = 0; Dy = 0
            for g in G: ph = pl[g]*fs/5000/24; y = A[g][pad+m0:pad+n-m0]; V[g], m = fitv(y, matrix(k, ph), V[g]); M.append(m); a, b = fitk(y, V[g], ph); DD = DD+a; Dy = Dy+b
            print(nm, "round", it, "miss", np.round(M, 1), flush=True); k = np.linalg.solve(DD+np.eye(KN)*DD.trace()/KN*1e-4, Dy)
        j = np.arange(-4*Q, 4*Q+1); print("curve, every half step from 0:", np.round(k[H*Q::Q//2][:24], 3)); print("height at the middle %.3f, sum of whole steps %.3f, sum of half steps %.3f" % (k[H*Q], k[::Q].sum(), k[Q//2::Q].sum()))
    np.save(sys.argv[1].replace("letters", "kernel").replace(".npz", ".npy"), k)
