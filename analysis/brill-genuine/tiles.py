"""Where in the 840 rows is the rhythm seen?  python3 -B analysis/brill-genuine/tiles.py > analysis/brill-genuine/tiles.txt"""
import sys; sys.path.insert(0, "analysis/brill-genuine")
from lib import *
def run(name, Y):
    n = [0, 0]; print(name)
    for a in range(160, 1000, 140):
        o = []
        for b in range(0, 1000, 250):
            q = Y[a:a + 140, b:b + 250]; c = wave(steps(q, 1, 12), .22671, b); r = wave(steps(q, 0, 12), .22628, a); d, e = turn(c[1], 174), turn(r[1], 76); n[0] += abs(d) <= 60; n[1] += abs(e) <= 60; o.append("%.1f/%+4.0f  %.1f/%+4.0f" % (c[0], d, r[0], e))
        print("  rows %d-%d  columns, rows:  " % (a, a + 139) + "  |  ".join(o))
    print("  within 60 degrees: columns %d, rows %d of 24" % tuple(n))
run("the copy", luma(posted())); run("patchwork", luma(np.asarray(Image.open("analysis/brill-genuine/OUR-PATCHWORK-not-original.jpg")).astype(float)))
