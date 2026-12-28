"""seam.py WORK > seam.txt : is the curved pattern of BELT 22 a picture or a gliding tone?"""
import sys, runpy, glob, numpy as np
from PIL import Image
sys.argv = ["x", sys.argv[1], "none"]; exec(open('look.py').read().split(chr(10)+'if __name__')[0]); from scipy.ndimage import uniform_filter1d
def seam(e, w): h = len(e)//w-1; d = np.abs(np.diff(e[:h*w+1])).reshape(h, w).mean(0); return d.max()/np.median(d), int(d.argmax())
for t, s, a in (("BE22", "L", 30.18), ("BE12", "L", 67.79)):
    v, R, l = get(t, s, a); print("%s %s: %d values at %.2f a second" % (t, s, len(v), R))
    for p in (0, 1):
        e = v[p::2].astype(float); sm = np.convolve(e, np.ones(3)/3, "same"); per = []
        for k in range(0, len(sm)-1024, 512):
            u = sm[k:k+1024]-sm[k:k+1024].mean(); c = np.correlate(u, u, "full")[1023:]/(u@u); j = 24+int(c[24:60].argmax()); per.append((j, round(float(c[j]), 2)))
        print("  every second value from %d: neighbours alike %.2f; seam at rows of 32 to 36: %s; period and likeness each 512 values: %s" % (p, np.corrcoef(e[1:], e[:-1])[0, 1], ["%d: %.2f" % (w, seam(sm, w)[0]) for w in range(32, 37)], per))
for z in (32, 48):
    o = []
    for f in sorted(glob.glob("/usr/share/icons/hicolor/%dx%d/apps/*.png" % (z, z)))[:12]:
        q = np.asarray(Image.open(f).convert("RGBA"))[:, :, 3].astype(float).ravel()+np.random.default_rng(1).normal(0, 12, z*z) if Image.open(f).size == (z, z) else None
        if q is not None: o.append(seam(np.convolve(q, np.ones(3)/3, "same"), z)[0])
    print("known pictures %d wide: seam %s" % (z, np.round(o, 2).tolist()))
