"""phase.py NAME SIDE PIECE [window s] [harmonic] : place of the joins inside a step of PIECE samples, window by window: a true length keeps one place, or jumps where the sound was cut; another length drifts evenly. Uses R and 1,600 to 6,000 Hz together."""
import sys, numpy as np; from sounds import *; from follow import find; from foldp import curves
n, s, P_ = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); W = float(sys.argv[4]) if len(sys.argv) > 4 else 20.; f, ch, sr, _ = find(n); x = read(f, 0, 700, ch, sr)[s].astype(float); C = curves(x, sr, 32); k = 32*44100/sr; o = []; m = int(W*sr/32); L = min(map(len, C.values()))
for a in range(0, L-m+1, m):
    t = (np.arange(a, a+m)+.5)*k; z = []
    for h in (2, 3):
        q = sum((lambda v: ((v-v.mean())/v.std()*np.exp(-2j*np.pi*h*t/P_)).sum())(C[b][a:a+m]) for b in ("R", "1600-6000")); z.append(q)
    g = np.arange(0, 1, .002); e = sum(np.abs(z[i])*np.cos(2*np.pi*h*g-0+np.angle(z[i])) for i, h in enumerate((2, 3))); o.append((a*32/sr, g[e.argmin()]*P_, abs(z[0])/np.sqrt(m), abs(z[1])/np.sqrt(m)))
print(n, s, "piece", P_, "| start s: place of the dip in samples (strength of overtones 2, 3)"); print("  ".join("%.0f: %.0f (%.1f %.1f)" % q for q in o))
