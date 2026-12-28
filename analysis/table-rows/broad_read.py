"""broad_read.py: reads BROAD 0's sound as values 0 to 255 at 4,419.20 a second. read(a, b) gives the values and the time of the first. Lowest level = 0, highest = 255."""
import glob, numpy as np
from confirm import load, SR
C = 4419.20; F = glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*BROAD 0-*.webm")[0]; LO, HI = -.715, .725
def read(a, b, step=2.):
    """in pieces of 2 s; the phase is the one where the wave stands stillest between neighbouring reading points, and may move by a tenth of a value from piece to piece"""
    x = load(F, "L", a, b+.05); n = int((b-a)*C); t = np.arange(n)/C; k = int(step*C); out = []; P = np.arange(20)/20
    g = np.array([[np.abs(np.interp((t[i:i+k]+(p+.12)/C)*SR, np.arange(len(x)), x)-np.interp((t[i:i+k]+(p-.12)/C)*SR, np.arange(len(x)), x)).mean() for p in P] for i in range(0, n, k)]); p = P[g.mean(0).argmin()]; z = np.exp(2j*np.pi*P); 
    for j, i in enumerate(range(0, n, k)): out.append(np.interp((t[i:i+k]+p/C)*SR, np.arange(len(x)), x))
    v = (np.concatenate(out)-LO)/(HI-LO)*255; return v, a+p/C, g.mean(0)
