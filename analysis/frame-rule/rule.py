"""The rule, as numbers only: which picture does each saved frame show? No video is read here.
Picture k of a film of F pictures a second is due at place t = k x f / F + L of the saved film (f frames a second, L = lateness in frames). A program that saves at a constant rate
writes a picture at the next free place n, unless it is more than E places behind (t < n - E): then the picture is left out. E is the only free number.
  ffmpeg 2.8 to 3.4, constant rate:  E = 2.1             (its limit is 1.1 and it adds the length of a picture, rounded to a whole frame: 1)
  today's ffmpeg, constant rate:     E = 1.1 + f / F     (the length is not rounded)
  first picture on the nearest place ("N", LOCK): E = 0.5
Run from the project folder:  nice PYTHON -B analysis/frame-rule/rule.py WORK > analysis/frame-rule/rule.txt   (WORK: scratch folder; ffmpeg is used to test the rule on numbered films)"""
import sys
from fractions import Fraction as Fr
import numpy as np
def kept(N, F, E, f=30, L=0):
    """list of the pictures shown, for a film of N pictures; only leaving out, no repeats"""
    F, E, L = Fr(F), Fr(E), Fr(L); a = Fr(f) / F; q = a.denominator * 1; out = []; n = 0
    num, den = a.numerator, a.denominator; lim = E + L           # k x num / den >= n - lim
    for k in range(N):
        if Fr(k * num, den) >= n - lim: out.append(k); n += 1
    return np.array(out)
def fast(N, F, E, f=30):
    """the same without a loop: frame n shows the larger of n and the first picture that is late enough"""
    a = Fr(F) / f; e = Fr(E); n = np.arange(int(N / a) + 40, dtype=np.int64); p, q = a.numerator, a.denominator; r = e.numerator; s = e.denominator
    k = -((-(n * s - r) * p) // (q * s)); k = np.maximum(k, n); return k[k < N]
def cells(F, lo, hi, f=30):
    """borders of E between which the list does not change"""
    d = (Fr(f) / Fr(F)).denominator; return [Fr(i, d) for i in range(int(lo * d), int(hi * d) + 2)]
OLD = Fr(21, 10); NEW = lambda F: Fr(11, 10) + 30 / Fr(F)
FILMS = [("BRINE", 10000, "111/2", 5407), ("BREADTH", 893712, "34", 788571), ("CLEAN", 32768, "31", 31713), ("LOCK", 62500, "38", 49342), ("BRILL 49999", 50000, "38", 39474), ("BRING", 21609, "60", 10806)]
if __name__ == "__main__":
    m = open("analysis/first-frames/made.py").read(); exec("import subprocess, os\nW = sys.argv[1]\n" + m[m.index("def film"):m.index("T = 1024")])
    print("video | pictures, speed, frames held | rule: count, first 12 left out")
    for t, N, F, h in FILMS:
        out = lambda k: sorted(set(range(3000)) - set(k.tolist()))[:12]
        for nm, E in (("old ffmpeg, 2.1", OLD), (f"today's ffmpeg, {float(NEW(F)):.3f}", NEW(F)), ("nearest place, first kept, 0.5", Fr(1, 2))):
            k = fast(N, F, E); assert N > 1e5 or (k == kept(N, F, E)).all(); c = cells(F, 0, 3); lo = max(x for x in c if x < E); print(f"{t} | {N} at {F}, {h} | {nm}: {len(k)}, {out(k)}, last {k[-2:].tolist()} | same list for E from {float(lo):.3f} to {float(lo + c[1] - c[0]):.3f}")
        if N < 1e6: x = save(N, F, "cfr"); k = fast(N, F, NEW(F)); j = min(len(x), len(k)); print(f"   ffmpeg run here: {len(x)} frames, first left out {out(x)}; equal to the formula in {100 * (x[:j] == k[:j]).mean():.3f}% of the frames")
