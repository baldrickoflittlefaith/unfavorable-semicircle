"""bins.py NAME SIDE PIECE... : is a listed length real, or the coder's line folded into the bins? Agreement of quarters with 24, 31, 37, 43, 48 bins (a real join keeps it, a folded line does not), and the lines themselves at 1 to 5 times the rate (power over the middle of its surroundings, chance about 1)."""
import sys, numpy as np; from sounds import *; from follow import find; from foldp import curves; from constants import folds
n, s = sys.argv[1], int(sys.argv[2]); f, ch, sr, d = find(n); x = read(f, 0, 600, ch, sr)[s].astype(float); C = curves(x, sr, 32); k = sr/44100
for P_ in map(float, sys.argv[3:]):
    a = [np.sort([folds(v.astype("f8"), np.array([P_*k/32]), 4, b)[0] for v in C.values()])[-3:].mean() for b in (24, 31, 37, 43, 48)]; L = []
    for h in range(1, 6):
        q = []
        for v in C.values(): t = np.arange(len(v)); w = np.hanning(len(v)); F0 = 44100/P_*h*32/sr; g = lambda F: abs((v*w*np.exp(-2j*np.pi*F*t)).sum())**2; m = 4/len(v); q.append(g(F0)/(np.median([g(F0+j*m) for j in range(-15, 16) if abs(j) > 1])/np.log(2)))
        L.append(np.mean(q))
    print("%-22s %d %7.1f  bins 24, 31, 37, 43, 48: %s | lines 1 to 5: %s" % (n, s, P_, " ".join("%.2f" % q for q in a), " ".join("%.1f" % q for q in L)), flush=True)
