"""tone2.py : the ripple on SLIM's ramps, against the place of the resting tone (tone.txt). Marks in CHECKS.txt."""
import numpy as np; from scipy.ndimage import maximum_filter1d as mx, uniform_filter1d as uf; from edge import raw
PH = {"SLIM 0": 84.6, "SLIM 1": -11.2}; sr = 4410; P = sr/71.25
for nm in PH:
    x = raw(nm); n = len(x); L = int(20*P); t = np.arange(n)/sr; S = []; sl = []
    for k in range(0, n-L, L):
        s = x[k:k+L]; q = np.arange(L); 
        if s.max() > 118 or s.min() < -118: continue
        c = np.polyfit(q, s, 2); r = s-np.polyval(c, q)
        if np.abs(r).max() > 2.5: continue
        S.append((k, r)); sl.append(np.polyfit(q, s, 1)[0]*sr/285)
    w = np.hanning(L); w = w/w.sum()*2; A = lambda f: np.array([(r*w*np.exp(-2j*np.pi*f*t[k:k+L])).sum() for k, r in S])
    z = A(71.25); m = z.mean(); lo = [abs(A(71.25+d*s).mean()) for d in np.arange(.5, 5.1, .5) for s in (1, -1)]; ph = (-np.degrees(np.angle(m))-PH[nm]*1) if False else (np.degrees(np.angle(np.conj(m)))-PH[nm]) % 360
    h = [z[i::4].mean() for i in range(4)]
    print(nm, len(S), "stretches of 20 turns; rise a value %.4f (middle %.4f)" % (np.mean(sl), np.median(sl)), "| ripple %.4f units, phase after the tone's peak %.0f degrees" % (abs(m), ph), "| luck, 20 other pitches: highest %.4f" % max(lo), "| four quarters:", [(round(abs(v), 3), int((np.degrees(np.angle(np.conj(v)))-PH[nm]) % 360)) for v in h])
