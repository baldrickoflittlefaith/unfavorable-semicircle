"""numbers16.py LETTERS.npz KEY.npy KERNEL.npy BYTES.npz OUT.npz : 16-bit numbers. High bytes set to 00 or FF, low bytes free, joining curve measured again."""
import sys; av = sys.argv; sys.argv = av[:3]+["sinc", "20"]
import numpy as np, kernel as K
A, key, pad, n, m0, fs, S, H = K.A, K.key, K.pad, K.n, K.m0, K.fs, K.S, K.H; k = np.load(av[3]); d = np.load(av[4]); B0 = d["b"]; pl = d["place"]*fs/5000/24; KN = K.KN
val = lambda b: (b-128)/128*S
def slot(b):
    """place of the high byte in a pair: the pair partners agree; of 4 cuts the one whose signed numbers are smoothest from record to record"""
    r = []
    for s in range(4):
        c = b[s:s+4992].reshape(-1, 4); q = []
        for lo in (0, 2): hi = np.where(c[:, lo+1] > 128, -256, 0); x = c[:, lo]+hi; q.append(np.mean(np.diff(x)**2)/2)
        r.append(min(q)+0*max(q)+sum(q))
    return int(np.argmin(r)), r
def highs(b, s): m = np.zeros(5000, bool); m[(s+1) % 2::2] = True; return m
def fitfix(y, M, v, fix, fv, it):
    MT = M.T.tocsr(); L = 1/(np.abs(M).sum(1).max()*np.abs(MT).sum(1).max()); u = v.copy(); u[fix] = fv; v = u.copy(); t = 1.
    for _ in range(it): raw = M@u; e = y-np.clip(raw, -S, S); e[(raw > S*.97) & (y > .88)] = 0; e[(raw < -S*.97) & (y < -.88)] = 0; w = np.clip(u+1.8*L*(MT@e), -S, S*127/128); w[fix] = fv; t2 = (1+np.sqrt(1+4*t*t))/2; u = w+(t-1)/t2*(w-v); v, t = w, t2
    raw = M@v; e = y-np.clip(raw, -S, S); e[(raw > S*.97) & (y > .88)] = 0; e[(raw < -S*.97) & (y < -.88)] = 0; return v, 1e3*np.sqrt(np.mean(e**2))
if __name__ == "__main__":
    G = sorted(key); V = {}; Y = {}; F = {}; SL = {}
    for g in G: s, r = slot(B0[g]); SL[g] = s; V[g] = np.zeros(5000+4*H+10); V[g][H:H+5000] = val(B0[g]); Y[g] = A[g][pad+m0:pad+n-m0]; F[g] = highs(B0[g], s); print("%r first low byte at %d of 4; roughness of the four cuts %s" % (key[g], s, np.round(np.array(r)/1e3, 1)))
    use = [g for g in G if np.load(av[1])["n"][g] >= 90]
    for it in range(10):
        M = []; DD = 0; Dy = 0
        for g in G if it == 9 else use:
            i = np.flatnonzero(F[g])+H; b = V[g][i]; v, m = fitfix(Y[g], K.matrix(k, pl[g]), V[g], i, np.where(b > 0, val(255), val(0)), 300 if it == 9 else 40); V[g] = v; M.append(m)
            if it < 9: a, c = K.fitk(Y[g], v, pl[g]); DD = DD+a; Dy = Dy+c
        print("round", it, "miss", np.round(M, 1), flush=True)
        if it < 9: k = np.linalg.solve(DD+np.eye(KN)*DD.trace()/KN*1e-5, Dy)
    b = np.array([V[g][H:H+5000]/S*128+128 for g in G]); np.savez(av[5], b=b, slot=[SL[g] for g in G], k=k, place=d["place"]); f = lambda q: np.sqrt(np.mean((q-np.round(q))**2))
    for g in G: q = b[g][~F[g]]; q = q[(q > 1) & (q < 254)]; print("%-4r low bytes: distance to whole numbers %.3f (%d)" % (key[g], f(q), len(q)))
    print("curve at the middle %.3f; sum of whole steps %.3f" % (k[H*K.Q], k[::K.Q].sum()))
