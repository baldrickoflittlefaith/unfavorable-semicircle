"""squares.py WORK SWEEP.tsv PATTERN... : frames that passed and hold squares of 16 pixels in different lights: is each square the one of the frame before, or one common new colour? Marks: CHECKS.txt"""
import sys; A = sys.argv; PAT = A[3:]; SW = A[2]; sys.argv = [A[0], A[1], A[1]]; from sheets import *; import re
def sq(q, W, H): y = q[:W*H].reshape(H, W).astype(float); return np.array([[np.median(y[j+3:j+13, i+3:i+13]) for i in range(0, W-15, 16)] for j in range(0, H-15, 16)]).ravel()
for p in PAT:
    n = ok = 0; T = 0
    for l in open(SW):
        v = l.rstrip("\n").split("\t")
        if not re.search(p, v[0]) or not v[6]: continue
        for h in v[6].split(";"):
            t = float(h.split(",")[1]); x, W, H = three(v[0], t); T += 1
            if len(x) < 2: continue
            a, b = sq(x[0], W, H), sq(x[1], W, H)
            if np.ptp(b) <= 5: continue
            n += 1; old = np.abs(b-a) <= 3; new = b[~old]; ok += old.any() and (len(new) == 0 or np.abs(new-np.median(new)).max() <= 3)
    print("%-12s passes %d, with squares of different light %d, of these old squares and one new colour %d" % (p, T, n, ok), flush=True)
