"""note26.py FOLDER SCRATCH : 0.2 s of BELT 5 from 362.83 s, speeded up by 26 semitones, laid on all of BELT 5. CHECKS.txt, step 2."""
import os, sys, numpy as np
from scipy.signal import resample
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tempo.py")).read().split("\nfor n in (5")[0]; exec(src)
x = np.asarray(load(5)[:, 0], "f8"); 
for start in (362.83, 362.73, 362.93):
    a = int(start * SR); p = x[a:a + int(.2 * SR)]; f = np.fft.rfft(p * np.hanning(len(p))); t = np.fft.rfftfreq(len(p), 1 / SR); print("from", start, "| strongest pitches", [round(float(t[i])) for i in np.argsort(-abs(f))[:4]], "Hz")
    for s in (0, 25, 25.5, 25.9, 26, 26.1, 26.5, 27, 38):
        q = resample(p, int(round(len(p) / 2 ** (s / 12)))); r = []
        for w in (q, q[::-1]): l = lay(w, x); l[max(0, a - 9000):a + 9000] = 0; i = int(abs(l).argmax()); r.append("%.3f at %.3f s" % (l[i], i / SR))
        print("   %5.1f semitones up, %4d samples: %s | backwards %s" % (s, len(q), *r))
