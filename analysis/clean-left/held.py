"""held.py [WORDLIST] : the texts of the two short sounds with their line ends held. Run: PYTHON -B held.py"""
import sys; from lib import *
from words import loopread, show, RATE
def rounds(x, s, n, first, cnt, per=8):
    i = np.arange(len(x)); u = (np.arange(n*per)+.5)/per; return np.array([np.interp((s+(u+n*(first+m))/RATE)*FS, i, x) for m in range(cnt)])+128
def out(nm, v, e, hold):
    f = np.array([i for i in range(len(v)) if i not in hold]); d = v[f]-np.round(v[f]); print("%s: misfit %.2f; %d free values, off whole numbers %.3f (chance 0.289), %d within 0.35" % (nm, e, len(f), np.sqrt((d**2).mean()), (np.abs(d) < .35).sum())); print("  "+" ".join(("%.1f" % v[i]) if i not in hold else "|" for i in range(len(v))).replace("| |", "|")); print("  "+show(np.round(v)))
if __name__ == "__main__":
    x = left(video(2), 284.49426, 321.1); al = np.concatenate([rounds(x, 1, 59, 1+k*2302/59, 23) for k in (0,)]); H = {}
    for i in [10+3*k for k in range(12)]+[49, 51, 53, 55]: H[i] = 13; H[i+1] = 10
    del H[43], H[44]                                                         # the last lines are left free
    for K in (28, 29):
        for p in (.14, .18, .22): print("start %.2f, pitches to %d: misfit %.3f" % (p, K, loopread(al, 59, p, K, H)[1]))
    v, e = loopread(al, 59, .18, 28, H); out("CLEAN 2", v, e, H); w = v
    r = np.array([loopread(al[k::4], 59, .18, 28, H)[0] for k in range(4)]); print("  spread over four quarters of the rounds: largest %.2f" % np.ptp(r, 0).max())
    x = left(video(0), 356.88551, 363.1777); al = rounds(x, 1, 143, 1, 4); K = 68; t = sorted((loopread(al, 143, p, K)[1], p) for p in np.arange(-.5, .5, .1)); print("CLEAN 0: rounds differ from their middle by %.2f; misfit by start" % np.sqrt(((al-np.median(al, 0))**2).mean()), " ".join("%.1f: %.2f" % (p, e) for e, p in t))
    for p in (-.1, 0., .1, .18):
        v, e = loopread(al, 143, p, K); print("start %.2f, misfit %.2f:" % (p, e), " ".join("%.0f" % q for q in v)); print("  ", show(v))
