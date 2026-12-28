"""long.py > long.txt : the seven laid on each other in pieces of 20 s, events only, fine tempos."""
import numpy as np; from feat import *
from scipy import fft as sf
X = {k: seven(k)[:, 0] for k in SEV}; X["STRAND 0"] = X["STRAND 0"][:int(39.2*SR)]; X["SECOND 737"] = X["SECOND 737"][:int(67.8*SR)]; L = 100; T = {k: ev(picture(x)) for k, x in X.items()}; QF = np.exp(np.arange(-np.log(2), np.log(2)+.001, .01)); NR = 512
FT = {k: sf.rfft2(t, (NR, 128)) for k, t in T.items()}; SM = {k: np.r_[0, np.cumsum((t**2).sum(1))] for k, t in T.items()}
res = {}
for a in X:
    for q in QF:
        E = ev(picture(X[a], q)); n = len(E)
        for s in range(0, n-L+1, 25):
            for d in (1, -1):
                A = E[s:s+L][::d]; G = np.conj(sf.rfft2(A, (NR, 128))); na = np.sqrt((A**2).sum())
                for b in X:
                    m = len(T[b])-L+1
                    if m < 1: continue
                    r = sf.irfft2(FT[b]*G, (NR, 128))[:m]; r = np.concatenate([r[:, -36:], r[:, :37]], 1)/(na*np.sqrt(np.maximum(SM[b][L:]-SM[b][:-L], 60)))[:, None]
                    if a == b: r[np.abs(np.arange(m)/RS-s/RS*q) < 4] = 0
                    j = int(r.argmax()); p, h = divmod(j, 73); res.setdefault((a, b, d), []).append((float(r.flat[j]), float(q), h-36, s/RS*q, p/RS))
for a in X:
    for b in X:
        f = sorted(res[a, b, 1], reverse=True); w = max(res[a, b, -1])[0]; g = [x for x in f if x[0] > w+.1]; line = [(x, y) for x in g[:200] for y in g[:200] if abs(x[3]-y[3]) >= 19 and x[2] == y[2] and abs(np.log(x[1]/y[1])) < .02 and abs((x[4]-y[4])-(x[3]-y[3])/x[1]) < 1]
        print("%s on %s: forwards %.2f, backwards %.2f; over the mark %d; pairs on one line %d%s | %s" % (a, b, f[0][0], w, len(g), len(line)//2, " <<" if line else "", "; ".join("%.2f tempo %.2f shift %+d from %.0f to %.0f" % x for x in f[:3])))
