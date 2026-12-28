"""BROAD: is the move by 70 columns a copy? Rows 48 to 288, columns 216 to 312 and the place 70 columns to the right   -> broad.txt, broad-place.png"""
import numpy as np
from PIL import Image
import sys; sys.path[:0] = ["analysis/leaning"]
from fix import load
b = np.asarray(load()["BROAD"]).astype(int); L = (b.max(2) > 30); out = open("analysis/copied-parts/broad.txt", "w")
P = L[48:288, 216:312]; W = lambda dy, dx: L[48 + dy:288 + dy, 216 + dx:312 + dx]
def show(n, P, W): print(n, "| lit", P.mean().round(3), "| likeness at 0 rows by columns:", [(d, round(float(np.corrcoef(P.ravel(), W(0, d).ravel())[0, 1]), 3)) for d in (40, 50, 60, 64, 66, 68, 69, 70, 71, 72, 74, 80, 90, 100)], file=out)
show("all", P, W); h = P.mean(1); print("rows that are lit more than half:", int((h > .5).sum()), "share of the lit pixels in them", round(float(P[h > .5].sum() / P.sum()), 3), file=out)
R = P - P.mean(1, keepdims=True); f = lambda d: (lambda q: q - q.mean(1, keepdims=True))(W(0, d).astype(float)); v = sorted(((round(float(np.corrcoef(R.ravel(), f(d).ravel())[0, 1]), 3), d) for d in range(24, 200)), reverse=True); print("less the mean of each row, columns 24 to 199, highest:", v[:8], "at 70:", [x for x in v if x[1] == 70], file=out)
g = lambda u: np.kron(u.astype(np.uint8) * 255, np.ones((4, 4), np.uint8)); q = L[40:290, 200:420]; Image.fromarray(g(q)).save("analysis/copied-parts/broad-place.png")
