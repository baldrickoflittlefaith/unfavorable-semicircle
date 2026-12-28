"""edge.py LETTERS.npz KEY.npy BYTES.npz NUMBERS.npz : joining curve = sinc with its band ending at e x clock (roll 0.006), gain 1. High bytes at 00 or FF. Miss in 1/1000 of full height, by e; then with low and high places exchanged."""
import sys; av = sys.argv; sys.argv = av[:3]+["sinc", "40"]
import numpy as np, kernel as K; sys.argv = av
A, key, pad, n, m0, fs, S, H = K.A, K.key, K.pad, K.n, K.m0, K.fs, K.S, K.H; Q = K.Q; T = (np.arange(K.KN)-H*Q)/Q; val = lambda b: (b-128)/128*S
def curve(e, roll=.006, gain=1.): f = np.linspace(0, .5, 4001); g = np.clip((e-f)/roll+.5, 0, 1); return gain*2*np.trapezoid(g*np.cos(2*np.pi*f*T[:, None]), f, axis=1)
def fit(y, M, v, fix, it, S1=S, signs=False):
    """high bytes: 00 or FF, whichever the free curve wants; decided again every 20 rounds"""
    MT = M.T.tocsr(); u = v.copy(); t = 1.; fv = np.where(v[fix] > 0, val(255), val(0)); u[fix] = fv; v = u.copy(); st = .9*5000/fs
    for z in range(it):
        raw = M@u; e = y-np.clip(raw, -S1, S1); e[(raw > S1*.97) & (y > .88)] = 0; e[(raw < -S1*.97) & (y < -.88)] = 0; g = MT@e; w = u+st*g
        if signs and z % 20 == 19: fv = np.where(v[fix]+6*st*(g[fix]) > 0, val(255), val(0)); t = 1.
        w = np.clip(w, -S, S*127/128); w[fix] = fv; t2 = (1+np.sqrt(1+4*t*t))/2; u = w+(t-1)/t2*(w-v); v, t = w, t2
    raw = M@v; e = y-np.clip(raw, -S1, S1); e[(raw > S1*.97) & (y > .88)] = 0; e[(raw < -S1*.97) & (y < -.88)] = 0; return v, 1e3*np.sqrt(np.mean(e**2)), e
if __name__ == "__main__":
    d = np.load(av[3]); SL = np.load(av[4])["slot"]
    for sw in (0, 1):
        print("low and high exchanged" if sw else "as read")
        for e in (.44, .455, .465, .475, .485, .495) if not sw else (.475,):
            r = []
            for s in "tse v":
                g = [k for k in key if key[k] == s][0]; v = np.zeros(5000+4*H+10); v[H:H+5000] = val(d["b"][g]); i = np.arange((SL[g]+1+sw) % 2, 5000, 2)+H; y = A[g][pad+m0:pad+n-m0]; r.append(fit(y, K.matrix(curve(e), d["place"][g]*fs/5000/24), v, i, 100)[1])
            print("  e %.3f  t s e space v:" % e, np.round(r, 1), flush=True)
