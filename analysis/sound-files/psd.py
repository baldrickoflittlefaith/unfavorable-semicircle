"""psd.py ITEMS OUT k/n [REGEX]: per window of 2^21 samples and channel: power in 1200 log-spaced bands (5 Hz to half the file's rate, dB), mean, sd, min, max.
One .npz per soundtrack in OUT. Nothing is judged here."""
import sys, pathlib, re, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from lib import *
from scipy.fft import rfft
O = pathlib.Path(sys.argv[2]); O.mkdir(exist_ok=True); k, n = map(int, sys.argv[3].split("/")); rx = sys.argv[4] if len(sys.argv) > 4 else "."
J = [i for i in items(sys.argv[1]) if re.search(rx, i["name"])]; J.sort(key=lambda i: i["dur"])
W = 1<<21; N = 1<<18
for q, it in enumerate(J):
    if q % n != k or (O/(it["id"]+".npz")).exists(): continue
    try:
        D, M = [], []
        for a in stream(it, W):
            if len(a) < 2048 or (len(a) < W//4 and D): continue
            nn = min(N, 1<<int(np.log2(len(a)))); w = np.blackman(nn).astype("f4"); f = np.arange(nn//2+1)*it["sr"]/nn
            fb = np.geomspace(5, it["sr"]/2*.999, 1201); ix = np.searchsorted(f, fb); row, m = [], []
            for c in range(a.shape[1]):
                x = a[:, c]; mu = x.mean(dtype="f8"); S = 0
                for i in range(0, len(x)-nn+1, nn//2 if len(x) > nn else nn): S = S + np.abs(rfft((x[i:i+nn]-mu).astype("f4")*w))**2
                cs = np.r_[0, np.cumsum(S.astype("f8"))]; hi = np.maximum(ix[1:], ix[:-1]+1); row.append(10*np.log10(np.maximum(cs[hi]-cs[ix[:-1]], 0)/(hi-ix[:-1])/nn+1e-12)); m.append([mu, x.std(dtype="f8"), x.min(), x.max()])
            D.append(row); M.append(m)
        np.savez_compressed(O/(it["id"]+".npz"), psd=np.array(D, "f2"), stat=np.array(M, "f4"), sr=it["sr"]); print(it["id"], it["name"], len(D), flush=True)
    except Exception as e: print("FAILED", it["id"], it["name"], repr(e), flush=True)
