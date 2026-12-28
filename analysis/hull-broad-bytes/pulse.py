"""pulse.py DIR : the shape of lone peaks in HULL's parts. Run: PYTHON -B pulse.py DIR"""
import sys, numpy as np; x = np.load(sys.argv[1]+"/hull.npy")/128.+128; FS = 44100; R = 1829.72; S = FS/R
def lone(a, b, name):
    y = x[int(a*FS):int(b*FS)]; out = []; pos = []; q = int(3*S); i = q
    while i < len(y)-q:
        if y[i] > 60 and y[i] == y[i-12:i+13].max():
            w = y[i-q:i+q+1]
            if max(np.abs(w[:q-int(1.6*S)]).max(), np.abs(w[q+int(1.6*S)+1:]).max()) < 25:
                s = w[q-6:q+7]; c = np.polyfit(np.arange(-6, 7), s, 2); d = -c[1]/2/c[0]
                if abs(d) < 5: out.append(np.interp(np.arange(-2.5, 2.51, .125)*S+q+d, np.arange(2*q+1), w)/w.max()); pos.append(i+d+int(a*FS))
            i += q//2
        i += 1
    o = np.array(out); t = np.arange(-2.5, 2.51, .125); print("%s: %d lone peaks; mean height by distance in values:" % (name, len(o))); print("   "+"  ".join("%.2f:%.2f" % (d, v) for d, v in zip(t, np.median(o, 0)) if d >= 0))
    p = np.array(pos)/S; best = max((abs(np.exp(2j*np.pi*(p*f)).mean()), f) for f in np.linspace(.999, 1.001, 2001)); print("   peaks lie on one grid at %.3f a second: agreement %.3f of 1 (chance %.2f)" % (R*best[1], best[0], (np.log(200)/len(p))**.5)); return p
print("sharp filter: "+"  ".join("%.2f:%.2f" % (d, max(0, np.sinc(.955*d))) for d in np.arange(0, 2.51, .125)))
for a, b, n in ((.8, 12.1, "0.8 to 12.1"), (12.13, 15.9, "12.1 to 15.9"), (15.9, 20.3, "15.9 to 20.3")): lone(a, b, n)
