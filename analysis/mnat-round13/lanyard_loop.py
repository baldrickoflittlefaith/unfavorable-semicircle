"""Test 17 of CHECKS.txt: would a loop of 80 frames in LANYARD be found? nice PY -B analysis/mnat-round13/lanyard_loop.py MP4 > analysis/mnat-round13/lanyard_loop.txt   (from the project folder; MP4: the archive's copy)"""
import sys; sys.path.insert(0, "analysis/lanyard-page")
from course import *
b, K = pictures(sys.argv[1]); b = b[14:].astype(np.float32); n = len(b); loop = b[84:164][np.arange(n) % 80]; print("frames", n)
def curve(Q): E = excess(Q); return np.array([np.diagonal(E, L).mean() if L else 0 for L in range(301)])
def low(c, L): return c[L] == c[L - 8:L + 9].min()
for s in (0, .1, .2, .3, .4, .5, .75):
    c = curve((1 - s) * b + s * loop); print(f"loop's share {s:.2f}: at 80, 160, 240: {c[[80, 160, 240]].round(2).tolist()}; lowest within 8 frames: {[bool(low(c, L)) for L in (80, 160, 240)]}; lowest there: {[int(L - 8 + c[L - 8:L + 9].argmin()) for L in (80, 160, 240)]}", flush=True)
