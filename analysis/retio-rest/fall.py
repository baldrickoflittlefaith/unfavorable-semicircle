"""fall.py SOUND [Hz lo hi] : how fast do lines slide, without any record? Pictures of pitch and time (96 rows an octave) compared with themselves 0.6 to 6 s later, moved by k x delay semitones, for k from -1 to +1 a second (+ = falls). By stretches of 10 s; score in spreads over all k."""
import sys, numpy as np; from snd import *; import search
search.HOP = 20; a = np.load(sys.argv[1]).astype(float) if sys.argv[1].endswith("npy") else read(sys.argv[1]); lo, hi = [float(v) for v in sys.argv[2:4]] if len(sys.argv) > 3 else (100., 720.); PER = 96; n = int(PER*np.log2(hi/lo)); o = search.cq(a, lo, n, 16384, PER)
from scipy.ndimage import uniform_filter1d as uf
o = o-uf(o, 65, axis=0); o = o-o.mean(1, keepdims=True); o = np.clip(o, 0, None); o -= o.mean(0); K = np.arange(-1, 1.0001, .02); W = 200; out = []
for s in range(0, o.shape[1]-W-120, W):
    r = np.zeros(len(K))
    for i, k in enumerate(K):
        for d in range(12, 121, 6):
            m = int(round(k*d/20*PER/12)); X = o[max(0, m):n+min(0, m), s:s+W]; Y = o[max(0, -m):n-max(0, m), s+d:s+d+W]
            if len(X) > 48: r[i] += (X*Y).sum()/np.sqrt((X*X).sum()*(Y*Y).sum())
    z = (r-np.median(r))/(1.48*np.median(np.abs(r-np.median(r)))); u = []
    for i in np.argsort(-z):
        if all(abs(i-j) > 3 for j in u): u.append(i)
        if len(u) == 3: break
    print("%5.0f s: " % (s/20+5)+"  ".join("%+.2f st/s down (%.1f; %.3f)" % (K[i], z[i], r[i]/19) for i in u), flush=True)
