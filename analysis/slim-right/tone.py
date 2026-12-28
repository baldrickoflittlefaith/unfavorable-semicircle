"""tone.py : the resting tone of SLIM's right side: middle and size fitted on the uncut part of the wave (over -115 units), 4,410 places a second. Prediction in CHECKS.txt."""
import numpy as np, sys; from edge import raw
for nm in ("SLIM 0", "SLIM 1"):
    x = raw(nm); sr = 4410; P = sr/71.25; o = []; tops = []
    for k in range(0, len(x)-int(8*P), int(8*P)):
        s = x[k:k+int(8*P)]; t = (np.arange(len(s))+k)/sr*2*np.pi*71.25; ok = s > -115
        if s.max() > 20 or s.max() < 0 or ok.mean() < .3 or ok.mean() > .8: continue
        A = np.c_[np.ones(ok.sum()), np.cos(t[ok]), np.sin(t[ok])]; c, *_ = np.linalg.lstsq(A, s[ok], rcond=None); r = (s[ok]-A@c).std()
        if r < 1.5: o.append((c[0], np.hypot(c[1], c[2]), np.degrees(np.arctan2(c[2], c[1])), r, np.median(np.abs(s[s < -122]))))
    o = np.array(o); m = np.median(o, 0); print(nm, len(o), "pieces of 8 turns: middle %.2f, size %.2f, phase %.1f degrees, miss %.2f, floor at -%.2f; top %.2f" % (*m, m[0]+m[1]), "| spread of middle %.2f, size %.2f, phase %.1f" % tuple(o[:, :3].std(0)), "| in units of floor = 128: middle %.2f size %.2f" % (m[0]*128/m[4], m[1]*128/m[4]))
    print("   phase in 6 parts of the sound", [round(float(np.median(q)), 1) for q in np.array_split(o[:, 2], 6)])
print("VOX, FF 7F: middle -82.5, size 90.9.  IMA, FF 7F: middle -68.0, size 120.0")
