"""along.py NAME RATE STEP LENGTH : strength (over luck) and phase of the tones at R/4, R/2 and R along a soundtrack. Run: PYTHON -B along.py BROAD 4419.19 33 30"""
import sys; from lib import *
n, R, st, L = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); x = read(n).astype("f4"); T = len(x)/FS; out = []
for a in np.arange(.3, T-L, st):
    i = np.arange(int(a*FS), int(a*FS)+int(L*FS)); y = x[i]*np.hanning(len(i))
    if np.abs(x[i]).max() < .01: continue
    r = []
    for m in (.25, .5, 1):
        c = [np.dot(y, np.exp(-2j*np.pi*(R*m*q/FS)*i)) for q in (1, *(1+k*3e-5*30/L*4419/R for k in (-7, -5, -4, 4, 5, 7)))]; r += [abs(c[0])/np.sqrt(np.mean(np.abs(c[1:])**2)), np.angle(c[0])/2/np.pi % 1]
    out.append([a]+r); print("%6.0f s  R/4 %5.1f (%.2f)  R/2 %5.1f (%.2f)  R %5.1f (%.2f)   mean %6.1f  at 0: %4.1f%%  over 128: %4.1f%%" % (a, *r, x[i].mean()*128+128, 100*(x[i] < -.985).mean(), 100*(x[i] > 0).mean()), flush=True)
