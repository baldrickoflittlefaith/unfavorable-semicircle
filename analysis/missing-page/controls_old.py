"""The same test for seasons 4, 5, 6 and 10, at the settings used for them: their true order against copies cut into pieces of 20 to 60 videos and put in random order. Part D of CHECKS.txt.
Run from the project folder: TIMES_TMP=/an/empty/folder nice python3 -B analysis/missing-page/controls_old.py > analysis/missing-page/controls_old.txt"""
import sys; sys.path.insert(0, "analysis/missing-page")
from controls import *
for s in (4, 5, 6, 10):
    x = season(s)[0]
    for name, make in (("true order", lambda x, r: x), ("pieces", pieces)):
        out = []
        for seed in range(1, 2 if name == "true order" else 6):
            y = make(x, np.random.default_rng(seed)); n = len(y); hid = hidden(n); g = fit(y, 100, None, hid, G=3500, q=.15, m=.3)
            out.append((straight(y, np.zeros(n, int), 100, hid), straight(y, g, 100, hid), g[-1]))
        print(f"season {s} {name}, {n} videos: as it stands | hidden after, gaps placed:", "; ".join("%.2f | %.2f %d" % o for o in out), flush=True)
