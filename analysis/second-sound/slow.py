"""slow.py > slow.txt : characters held for 0.3 to 5 s, under everything above 20 Hz (step 5). Known case: DUAL 5."""
import numpy as np, glob; from feat import *
rng = np.random.default_rng(4)
def low(x, sr, fc=20):
    N = len(x); F = np.fft.rfft(x); f = np.fft.rfftfreq(N, 1/sr); F *= np.exp(-(f/fc)**2*.35); y = np.fft.irfft(F, N); return y[::sr//200]
def holds(y, tol, mn=.3):
    o = []; a = 0; w = int(.1*200)
    m = np.array([y[i:i+w].mean() for i in range(0, len(y)-w, w)]); s = np.array([y[i:i+w].std() for i in range(0, len(y)-w, w)]); i = 0
    while i < len(m):
        j = i
        while j+1 < len(m) and abs(m[j+1]-m[i:j+1].mean()) < tol and s[j+1] < tol: j += 1
        if (j-i+1)*.1 >= mn and s[i] < tol and abs(m[i:j+1].mean()) > .02: o.append((i*.1, (j-i+1)*.1, m[i:j+1].mean()))
        i = j+1
    return o
U = np.exp(np.arange(np.log(.2/128), np.log(1.05/128), 5e-4))
def fit(v): 
    c = np.abs(v)[None]/U[:, None]; k = (128-np.sign(v)[None]*-1*0-np.round(c)); ok = (np.round(c) <= 119).all(1) & (np.round(c) >= 2).all(1); m = np.sqrt((((c+.5) % 1-.5)**2).mean(1)); m[~ok] = 9; j = m.argmin(); return m[j], U[j]
J = [("DUAL 5 (known text)", glob.glob(P+"/archive-org/unfavorablesemicircle_201912/youtube2/*DUAL 5-*")[0], 200)]+[(k, Y+v+".mp4", None) for k, v in SEV.items()]
for n, f, t in J:
    x = load(f, 48000, ss=600 if t else None, t=t); x = x[:int(39*48000)] if n == "STRAND 0" else x[:int(67.8*48000)] if n == "SECOND 737" else x
    for c in (0, 1):
        y = low(x[:, c].astype(float), 48000)
        for tol in (.003, .01):
            h = holds(y, tol); v = np.array([q[2] for q in h]); 
            if len(v) < 5: print("%s %s, tolerance %.3f: %d holds, too few for text" % (n, "LR"[c], tol, len(v))); continue
            m, u = fit(v); L = [fit(rng.uniform(v.min(), v.max(), len(v)))[0] for _ in range(200)]; print("%s %s, tolerance %.3f: %d holds, middle %.1f s; miss %.3f of a unit; as good in %.3f of random lists" % (n, "LR"[c], tol, len(v), np.median([q[1] for q in h]), m, np.mean(np.array(L) <= m)))
