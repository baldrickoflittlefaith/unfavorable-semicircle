"""coordinator_check.py : written apart from the agent's programs. Do long, thin averages foretell hidden dots of GOLDEN better than round ones?
Lit (any channel over 40) or not, for the bottom left and the top left panel. A fifth of the places is hidden, five times. Foretold share = weighted average of the places kept. Round: Gaussian, widths 1 to 8.
Oriented: per place the average, among 12 directions of a Gaussian 3 times as long as wide, that best foretold the KEPT dots nearby (each left out of its own average, errors averaged with width 6), together with the round ones.
The width of the round baseline is the best one on the hidden places themselves, which favours the baseline. Score: mean natural log likelihood of the hidden places, in thousandths."""
import sys, numpy as np; sys.path.insert(0, "analysis/golden-strip"); sys.path.insert(0, "analysis/dithering"); sys.path.insert(0, "analysis/shared-sources")
from scipy.signal import fftconvolve
from PIL import Image
g = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(int); print(g.shape)
def ker(a, b, th):
    n = int(3*max(a, b))+1; y, x = np.mgrid[-n:n+1, -n:n+1]; u = x*np.cos(th)+y*np.sin(th); v = -x*np.sin(th)+y*np.cos(th); k = np.exp(-u*u/2/a/a-v*v/2/b/b); return k/k.sum()
conv = lambda z, k: fftconvolve(z, k, "same")
def ll(p, z): p = np.clip(p, .002, .998); return z*np.log(p)+(1-z)*np.log(1-p)
for name, p, step in (("bottom left", g[386:674, 0:384], 1), ("top left", g[0:376, 0:384], 2)):
    z = (p.max(2) > 40).astype(float); use = np.ones(z.shape, bool)
    if step == 2: use[1::2, 1::2] = False
    R, O = {w: [] for w in (1, 1.4, 2, 2.8, 4, 5.6, 8)}, []
    for s in range(5):
        hide = (np.random.default_rng(s).random(z.shape) < .2) & use; k = (use & ~hide).astype(float); mean = (z*k).sum()/k.sum(); est, err = [], []
        cand = [("r", w, ker(w, w, 0)) for w in R]+[("o", w, ker(3*w, w, t)) for w in (.8, 1.4, 2.4) for t in np.arange(12)*np.pi/12]
        near = conv(k, ker(6, 6, 0))+1e-9
        for kind, w, K in cand:
            c = K[K.shape[0]//2, K.shape[1]//2]; a = conv(z*k, K); b = conv(k, K); q = (a+.02*mean)/(np.maximum(b, 0)+.02); loo = (a-c*z*k+.02*mean)/(np.maximum(b-c*k, 0)+.02)
            if kind == "r": R[w].append(ll(q, z)[hide].mean())
            est.append(q); err.append(conv(-ll(loo, z)*k, ker(6, 6, 0))/near)
        E = np.array(err); W = np.exp(-60*(E-E.min(0))); O.append(ll((W*np.array(est)).sum(0)/W.sum(0), z)[hide].mean())
    w = max(R, key=lambda w: np.mean(R[w])); d = 1000*(np.array(O)-np.array(R[w])); print("%s: best round width %s, score %.1f; with directions %.1f; gain %.1f, spread between the five sets %.1f, lowest %.1f" % (name, w, 1000*np.mean(R[w]), 1000*np.mean(O), d.mean(), d.std(ddof=1), d.min()))
