"""look.py : heights that hold the ends, and the spectrum round half the rate. Run: PYTHON -B look.py"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "resting-low"))
from lib import *; from scipy.signal import welch
for n, R, pl in (("HULL", 1829.76, ((.2, 11.6), (12.2, 3.6), (16.2, 4))), ("HULL-R", 1829.76, ((.2, 11.6), (16.2, 4))), ("BROAD", 4419.2, ((3, 60), (95, 60), (700, 60), (1100, 60), (1400, 60), (1590, 60), (1800, 60), (1900, 60), (2500, 60), (2840, 60), (3100, 60)))):
    for a, d in pl:
        x = read(n, a, d); h, e = np.histogram(x, np.linspace(-1.1, 1.1, 441)); h = h/len(x); t = [(round(float(e[i]+.0025), 3), round(float(h[i]), 3)) for i in np.argsort(-h)[:5]]
        f, s = welch(x, FS, nperseg=8192); s = 10*np.log10(s); q = [round(float(np.median(s[(f > R*u-R*.012) & (f < R*u+R*.012)])), 0) for u in (.3, .4, .44, .46, .47, .48, .49, .5, .52, .55, .6, .8, 1.2)]
        print("%-6s %5.0f s min %.3f max %.3f mean %.3f 0.1/99.9%% %.3f %.3f 99%% %.3f | most common %s | dB at R x .3 .4 .44 .46 .47 .48 .49 .5 .52 .55 .6 .8 1.2: %s" % (n, a, x.min(), x.max(), x.mean(), *np.percentile(x, [.1, 99.9, 99]), t, q), flush=True)
