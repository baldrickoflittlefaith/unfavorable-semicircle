"""peaks.py NAME SIDE LO HI [from seconds] : single steady rates over a whole sound, no overtones asked: the spectra of R and the bands over the whole length, each over its surroundings, their logarithms averaged; the strongest peaks."""
import sys, numpy as np; from sounds import *; from follow import find; from foldp import curves
n, side, lo, hi = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); a, d = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0, 600); f, ch, sr, D = find(n); x = read(f, a, d, ch, sr)[side].astype(float); C = curves(x, sr); N = 1 << int(np.ceil(np.log2(len(C["R"])))+1); fr = sr/16/N; T = 0
for k, v in C.items():
    S = np.abs(np.fft.rfft(v*np.hanning(len(v)), N))**2; w = int(2/fr); m = len(S)//w; bg = np.median(S[:m*w].reshape(m, w), 1); bg = np.interp(np.arange(len(S)), np.arange(m)*w+w/2, bg)/np.log(2); T = T+(S/bg)*(1 if k == "R" else .5)
T /= 1+.5*(len(C)-1); i0, i1 = int(lo/fr), int(hi/fr); o = i0+np.argsort(-T[i0:i1]); u = []
for i in o:
    if all(abs(i-j)*fr > .03 for j in u): u.append(i)
    if len(u) == 18: break
print(n, side, "%.0f s, step %.4f:" % (len(x)/sr, fr), "  ".join("%.4f(%.1f)" % (i*fr, T[i]) for i in u))
