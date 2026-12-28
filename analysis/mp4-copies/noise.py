"""noise.py : part C. real7.py of round 7, its solution unchanged, on the WebM, the viewer's MP4 and YouTube's MP4 of CLEAN 2 and 3; the errors of the known characters compared one by one"""
from base import *; import numpy as np, lib7; lib7.FLOOR = 7.
import real7; from bed7 import *; E = {}
t = T[100:667]; w = ((t >= 33) & (t <= 64)) | ((t >= 65) & (t <= 90)) | ((t >= 97) & (t <= 122)) | (t >= 128)
for n in (2, 3):
    for kind in ("webm", "mp4", "rar"):
        x, (c, s0) = real7.where(n, kind); r = []
        for ds in np.arange(-.03, .031, .01):
            Y = np.mean([grid(x, s0 + ds / 200, 200, 767, o)[100:667] for o in (0, 2299, 4604)], 0); q, sd, m = solve(P, Y, held={i - 100: T[i] for i in LE if 100 <= i < 667}, ctx=(T[100-LAG:100], T[667:667+LAG])); r.append((m, ds, q))
        m, ds, q = min(r, key=lambda z: z[0]); d = q - t; E[n, kind] = d
        print("CLEAN %d %-4s misfit %.2f" % (n, kind, m), "".join(" | %s %d: right %.2f mean %+.2f RMS %.2f" % (nm, k.sum(), (abs(d[k]) < .5).mean(), d[k].mean(), np.sqrt((d[k]**2).mean())) for nm, a, b in (("digits and marks", 33, 64), ("capitals", 65, 90), ("small letters", 97, 122), ("over 127", 128, 255)) for k in [(t >= a) & (t <= b)]), flush=True)
    for a, b in (("webm", "mp4"), ("webm", "rar")):
        for nm, k in (("all", w), ("to 126", w & (t < 127))): print("  errors %s with %s, %s, %d characters: correlation %.2f; RMS %.2f and %.2f, of half the sum %.2f, of half the difference %.2f" % (a, b, nm, k.sum(), np.corrcoef(E[n, a][k], E[n, b][k])[0, 1], *[np.sqrt((z**2).mean()) for z in (E[n, a][k], E[n, b][k], (E[n, a][k] + E[n, b][k]) / 2, (E[n, a][k] - E[n, b][k]) / 2)]), flush=True)
