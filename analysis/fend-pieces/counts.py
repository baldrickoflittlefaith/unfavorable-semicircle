"""Squares in the five boxes, option on: calculated from the true chart and from the chart read back.  PYTHON -B counts.py WORK"""
from common import *; W = sys.argv[1]; k = {}
for n in ("fend", "practice", "A1", "A2", "A3", "B1", "B2"): z = np.load(f"{W}/{n}-mesh.npz"); f = lambda a: five(z[a + "V"][z[a + "F"]].mean(1)).sum(); k[n] = f("K"), f("S")
for a, b in (("fend", "practice"), ("practice", "A1"), ("A1", "A2"), ("A2", "A3"), ("A3", "B1"), ("B1", "B2")): print("%-9s true chart %d squares, read back %d: %+.2f%% | nothing dropped: %d, %d: %+.2f%%" % (b, k[a][0], k[b][0], 100 * (k[b][0] / k[a][0] - 1), k[a][1], k[b][1], 100 * (k[b][1] / k[a][1] - 1)))
