"""locate.py : where the list and the short text lie in CLEAN 2 (4:45)"""
from lib7 import *
x = left(video(2), 284.49426, 321.1)
for fr in np.arange(0, 1, .1):
    y = grid(x, 1 + (fr) / 200, 200, 7000)[:, 0]; b = B - B.mean(); c = np.array([np.corrcoef(y[o:o+767], B)[0, 1] for o in range(0, 7000 - 767)]); t = np.argsort(-c)[:5]; print("%.1f" % fr, [(int(o), round(float(c[o]), 4)) for o in t])
y = grid(x, 1 + .18 / 200, 200, 7100)[:, 0]; print(np.round(y[-200:-130]), np.round(y[:70]))
