"""hull_parts.py : misfit of HULL under the 0-to-255 rule at several rates, second by second. Run: PYTHON -B hull_parts.py"""
from floor import *
x = read("HULL")*128+128; Q = [915, 1829.72, 2744.6, 3659.44, 5489.2, 7318.9, 14637.8]
print("second  "+"  ".join("%8.1f" % q for q in Q))
for s in np.arange(0, 20, 1.):
    print("%5.0f   " % s+"  ".join("%8.2f" % np.median([min(fit(x, s+.1+j*.2, q, p, 40)[0] for p in (0, .25, .5, .75)) for j in range(4)]) for q in Q), flush=True)
