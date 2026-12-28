"""hullrate.py DIR : HULL's rate and start from the misfit of windows of 120 values, whole parts fitted at one rate. Run: PYTHON -B hullrate.py DIR"""
import sys; from solver import *
x = np.load(sys.argv[1]+"/hull.npy")
for a, b in ((.1, .75), (.8, 12.), (12.2, 15.8), (16., 20.2)):
    o = []; t = np.arange(a, b-125/1829, .066 if b-a > 5 else .03)
    for R in np.arange(1829.60, 1829.90, .02) if b-a > 5 else np.arange(1829.3, 1830.3, .1):
        k = np.round((t-a)*R); E = starts(x, a+k/R, R, 120, k=20); m = np.median(E, 0) if b-a > 5 else E.mean(0); o.append((m.min(), R, m.argmin()/20, m.max()))
    print("%.1f to %.1f s: (misfit, rate, start, worst start)" % (a, b), " ".join("%.2f/%.2f/%.2f/%.2f" % q for q in sorted(o)[:5]), "| end of the span: %.2f %.2f" % (o[0][0], o[-1][0]), flush=True)
