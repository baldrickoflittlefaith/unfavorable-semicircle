"""joins.py : regular joins, from the strength of the wave above its edge. Run: PYTHON -B joins.py > joins.txt"""
from lib import *; from lines import tones
from scipy.signal import butter, sosfiltfilt
J = [("GOLDEN", 1400, 100, 300), ("GOLDEN", 9000, 100, 300), ("CLEAN", 670, 100, 200), ("BROAD", 95, 100, 6300), ("BROAD", 1500, 100, 6300), ("BROAD", 2501, 100, 6300), ("HULL", .3, 10, 2700), ("HULL", 10, 10, 2700), ("FOLD", 4, 8, 5000), ("FOLD", 27, 9, 5000), ("LOYAL", 64, 100, 6000), ("LOYAL", 1200, 100, 6000), ("DIAGONAL", 45, 100, 6000), ("CRIMP", 1, 13, 8000), ("CRIMP", 49, 7, 8000)]
for n, t, d, lo in J:
    x = read(n, t, d); y = np.abs(sosfiltfilt(butter(4, [lo, 14000], "band", fs=FS, output="sos"), x)); y = np.log(y+1e-5); r = tones(y, 5, 5000, 14); r.sort(key=lambda q: -q[1]); print("%-9s %5.0f s: " % (n, t)+"  ".join("%.3f(%.0f)" % q for q in r), flush=True)
