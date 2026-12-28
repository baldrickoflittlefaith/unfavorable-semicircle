"""advance.py WORK NAME DISTANCE... : the reader's mean advance, from a straight line through all its places; error from 20 parts. Then the change of speed, in per cent as Audacity's window asks for it (three decimals)."""
import sys, numpy as np
W = sys.argv[1]
for a in sys.argv[2:]:
    n, S = a.split("="); S = float(S); pos = np.load(f"{W}/path_{n}.npz")["pos"].astype(float); k = np.arange(len(pos)); f = np.polyfit(k, pos, 1); r = pos-np.polyval(f, k); m = len(k)//20; b = r[:m*20].reshape(20, m).mean(1); se = b.std()*(1-0)/len(k)*12**.5/20**.5*1.0; se = max(se, r.std()*12**.5/len(k)**1.5)
    D = f[0]+S-5160; print("%-8s advance %.4f +- %.4f samples, distance %.2f: %.5f times slower, change of tempo %.5f +- %.5f per cent" % (n, D, se, S, S/D, 100*(D/S-1), 100*se/S))
