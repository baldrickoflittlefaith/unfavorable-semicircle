"""rules.py: which rule picks the pictures when a rate above 30 is brought to 30, for LOCK, RELOCK, BRILL 49999 and BRINE, and in YouTube's own copy of a counted video at 40 a second.
Run from the project folder: nice PYTHON -B analysis/speed-origin/rules.py > analysis/speed-origin/rules.txt"""
import glob, sys
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, "analysis/shotcut")
from speed_rule import B0, C, L0, rgb
from old_ffmpeg import old
def N(n, F, half_up=True):
    """rule N: each picture goes to the nearest place at 30 a second; the first that arrives is kept"""
    F = Fr(str(F)); out = []; k = 0
    while len(out) < n:
        t = Fr(k) * 30 / F + Fr(1, 2); place = t.numerator // t.denominator
        if not half_up and t.denominator == 1: place -= 1
        if place >= len(out): out.append(k)
        k += 1
    return np.array(out)
def fpsf(n, F):
    """the fps filter of ffmpeg 2.8 and 3.4 (vf_fps.c, read as text), rounding to the nearest: of the pictures that fall on one place the last is kept"""
    F = Fr(str(F)); out = []; k = 1; held = 0
    while len(out) < n:
        t = Fr(k) * 30 / F + Fr(1, 2); d = t.numerator // t.denominator - len(out); out += [held] * max(0, d); held = k; k += 1
    return np.array(out[:n])
rules = {"fps filter of ffmpeg 2.8 and 3.4": fpsf, "N (nearest place, first kept)": N, "nearest picture (p = 0.5)": lambda n, F: np.floor(np.arange(n) * float(F) / 30 + .5 + 1e-9).astype(int), "last before (p = 0)": lambda n, F: np.floor(np.arange(n) * float(F) / 30 + 1e-9).astype(int), "ffmpeg 2.8, -r 30": lambda n, F: old(n, F, 30)}
print("first pictures at 38:"); [print("  ", k, f(14, 38).tolist()) for k, f in rules.items()]
print("at 40, tie put early:", N(14, 40, False).tolist(), " seen in YouTube's copy: 0 1 3 4 5 7 8 9 11 12 13 15 16 17")
def test(name, x, Q, F, first=0):
    y = x.mean(1); n = len(y); res = {}
    for k, f in rules.items():
        s = f(n, F) + first; ok = s < len(Q); res[k] = np.corrcoef(y[ok], Q[s[ok]])[0, 1]
    print(name, F, " | ".join(f"{k} {v:.5f}" for k, v in res.items()), "| frames", n)
L, B = L0(), B0()
test("LOCK", rgb(C + "one-offs/lock.rgb"), L, 38); test("RELOCK", rgb(C + "one-offs/relock.rgb"), L, 38); test("BRILL 49999", rgb(C + "one-offs/brill-49999-long.rgb"), B, 38)
for k in range(16): test(f"BRINE {k}", rgb(C + f"brine/{k}.rgb"), B, 55.5, 10000 * k)
