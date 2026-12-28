"""belt_match.py NOISE_FOLDER: is a passage of rows in BELT or BROTHER a piece of one of season 15's noises, or of BRILL 49999, at another speed? See CHECKS.txt."""
import sys, glob, numpy as np
from scipy.signal import oaconvolve
from confirm import load, level, SR
W = [("BELT 20.mp4","L",274.46,275.20,5.2625),("BELT 10.mp4","L",38.55,39.20,5.1387),("BELT 14.mp4","L",165.14,166.25,6.6941),("BELT 20.mp4","L",324.71,326.94,65.4662),("BELT 20.mp4","L",288.3,291.27,29.267),("BELT 20.mp4","R",118.9,122,163.6597),("BELT 19.mp4","D",6.97,9.10,11.8839),("BELT 19.mp4","L",52.76,53.87,10.5993),("BELT 16.mp4","L",157.52,160.5,136.9432),("BELT 15.mp4","L",332.88,335.8,130.4348),("BELT 15.mp4","R",206.66,207.31,8.4334),("BELT 14.mp4","D",249.01,249.75,8.9346),("BELT 14.mp4","D",156.78,157.52,3.1626),("BELT 12.mp4","R",74.67,77.37,7.3168),("BROTHER 1-q6","D",11.89,17.83,367.7183)]
# rows known in the noises (ms), from noises.txt; every noise is tried at all of them
ROWS = sorted({34/44.1, 68/44.1, 28/44.1, 14/5., 24/44.1, 48/44.1, 160/44.1, 80/44.1})
N = {}
for f in sorted(glob.glob(sys.argv[1]+"/*")):
    l, r = load(f, "L", 0, 60), load(f, "R", 0, 60); N[f.split("/")[-1][:12]+"L"] = level(l, 60, 20000)
    if np.abs(l-r).max() > 1e-4: N[f.split("/")[-1][:12]+"R"] = level(r, 60, 20000)
f = glob.glob("one-offs/second-channel/*BRILL 49999-D9*")[0]
F = [l.rstrip("\n").split("\t")[4] for l in open("analysis/side-difference/list.tsv")]
def best(p, x):
    """highest likeness (either sign) of p along x"""
    if len(x) < len(p) or len(p) < 200: return 0, 0
    p = (p-p.mean())/(p.std()*len(p)**.5+1e-12); c = oaconvolve(x, p[::-1], "valid"); k = np.ones(len(p)); s, q = np.cumsum(np.r_[0, x]), np.cumsum(np.r_[0, x*x]); m = len(p); v = q[m:]-q[:-m]-(s[m:]-s[:-m])**2/m; r = np.abs(c)/np.sqrt(np.maximum(v, 1e-3*np.median(v)+1e-12)); i = r.argmax(); return float(min(r[i], 1)), i/SR
for nm, ch, a, b, T in W:
    g = [q for q in F if nm in q][0]; x = level(load(g, ch, a, b), 20, 20000); R = []; C = []
    for t in ROWS:
        for h in (.5, 1, 2):
            k0 = T/(t*h)                              # BELT is k0 times slower
            if not .4 < k0 < 40: continue
            for e in np.arange(-.001, .00101, .0005):
                k = k0*(1+e); y = np.interp(np.arange(0, len(x)-1, k), np.arange(len(x)), level(x, 20, min(20000, .45*SR/k)) if k > 1 else x)
                if len(y) < 1000: continue
                y = y[:2400]
                for n, z in N.items():
                    s, i = best(y, z); R.append((s, n, round(k, 4), round(i, 3))); C.append(best(y[::-1], z)[0])
    R.sort(reverse=True); print(nm, ch, a, f"row {T} ms | best:", R[:3], "| backwards, best: %.2f" % max(C, default=0), "| PASS" if R and R[0][0] >= .6 and R[0][0] >= 2*max(C) else "", flush=True)
