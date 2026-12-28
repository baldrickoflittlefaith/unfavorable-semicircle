"""Outline: how many squares each of the 16 boxes holds in the lower sheet, against the flat square slab with the same starts. PYTHON -B analysis/harvest-bands/corners.py WORK"""
import sys; sys.path.insert(0, "analysis/harvest-bands")
import numpy as np; from squares import squares
S = squares(); X = S[S[:, 0] < 45][:, 2:4]; C = np.load(sys.argv[1] + "/slab8.npz")["centre"]; n = int((C[:, 2] > 10.3).argmax()); box = lambda X: np.histogram2d(X[:, 1], X[:, 0], bins=[-11 + 34.5 * np.arange(5), -10.5 + 34.5 * np.arange(5)])[0]
T = []
for off in range(0, 1000, 25):
    i = (np.arange(45)[:, None] * 1006 + off + np.arange(116)).ravel(); T.append(box(C[i[i < n], :2]))
T = np.array(T); R = box(X); print("squares sent in each box, green rising upward, red to the right; in brackets the least and most in 40 square slabs with other starts")
for g in (3, 2, 1, 0): print("   " + "   ".join("%4d (%3d-%3d)" % (R[g, r], T[:, g, r].min(), T[:, g, r].max()) for r in range(4)))
