"""free.py NAME SIDE [LO HI] : no list of lengths: every piece length from LO to HI (1,000 to 5,500 samples) in steps that keep one phase over the whole sound; agreement of the four quarters (mean of the three best curves). Lengths that are simple fractions of an MP3 block (1,152) or of a coder block (1,024) are named. Prints the ten best."""
import sys, numpy as np; from sounds import *; from follow import find; from foldp import curves; from constants import folds
n, side = sys.argv[1], int(sys.argv[2]); lo, hi = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (1000., 5500.); f, ch, sr, D = find(n); x = read(f, 0, 600, ch, sr)[side].astype(float); e = np.flatnonzero(np.abs(x) > 1e-4); x = x[e[0]:e[-1]+1]; C = curves(x, sr, 32); k = sr/44100; T = len(x)/k; P = [lo]
while P[-1] < hi: P.append(P[-1]+.18*P[-1]**2/T)                 # a drift of .18 piece from start to end between steps
P = np.array(P); A = np.sort([folds(v.astype("f8"), P*k/32, 4, 40) for v in C.values()], 0)[-3:].mean(0); z = (A-A.mean())/A.std(); u = []
for i in np.argsort(-z):
    if all(abs(P[i]-P[j]) > 3*P[i]**2/T for j in u): u.append(i)
    if len(u) == 10: break
def rel(p):
    for b, t in ((1152, "MP3"), (1024, "coder")):
        for q in range(1, 9):
            r = p*q/b
            if round(r) and abs(r/round(r)-1) < .0004: return " = %d/%d of the %s block" % (round(r), q, t)
    return ""
print(n, side, "%d lengths tried; best: " % len(P)+"; ".join("%.2f (agree %.2f, z %.1f)%s" % (P[i], A[i], z[i], rel(P[i])) for i in u))
