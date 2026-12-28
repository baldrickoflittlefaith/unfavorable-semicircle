"""hullrate2.py DIR : is HULL played twice as fast after 12 seconds? Misfit (best and worst start) round 3,659.44 and at other rates. Run: PYTHON -B hullrate2.py DIR"""
import sys; from solver import *
x = np.load(sys.argv[1]+"/hull.npy")
for a, b in ((.8, 12.), (12.2, 15.8), (16., 20.2)):
    t = np.linspace(a, b-.1, 60)
    print("%.1f to %.1f s, each window its own start: " % (a, b)+"  ".join("%.0f: %.2f (%.2f)" % (R, np.median(E.min(1)), np.median(E.max(1))) for R in (1829.72, 3300, 3500, 3586, 3623, 3641, 3659.44, 3678, 3696, 3732, 3850, 5489, 7319) for E in [starts(x, t, R, 160, per=2 if R > 2000 else 3)]), flush=True)
    if a < 12: continue
    o = []; t = np.arange(a, b-.06, .03)
    for R in np.arange(3658.6, 3660.4, .1): k = np.round((t-a)*R); m = np.median(starts(x, a+k/R, R, 160), 0); o.append((m.min(), R, m.argmin()/20, m.max()))
    print("   one grid: (misfit, rate, start, worst start)", " ".join("%.2f/%.2f/%.2f/%.2f" % q for q in sorted(o)[:4]), flush=True)
