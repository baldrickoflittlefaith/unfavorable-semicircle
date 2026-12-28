"""FOND: does the list run from the beginning to the end of Remesh's order? Run from the project folder: python3 analysis/fond-page/surface/ends.py WORK   needs numpy, numba. WORK holds fond-fill.npz and fond-place.npz"""
import sys, numpy as np; sys.path.insert(0, "analysis/remesh-order"); from rule import remesh
R = remesh(6); z = np.load(sys.argv[1] + "/fond-fill.npz"); f, r = z["face"] + 1, z["rank"]; T = R.max() + 1
print("places in the whole order:", T); print("first squares placed (number, place):", list(zip(f[:4].tolist(), r[:4].tolist()))); print("last:", list(zip(f[-4:].tolist(), r[-4:].tolist())))
p, x, y, w = np.where(R >= 0); cut = np.zeros(T, bool); q = np.stack([x, y, w], 1); own = np.zeros(len(p), bool)
for a in range(3): own |= (q[:, a] == 32) & (p != a)          # edges in one of the three planes that halve the cube
cut[R[p, x, y, w]] = own; first = np.where(cut)[0]; print("edges in the three planes that halve the cube: places %d to %d, %d of them" % (first.min(), first.max(), len(first)))
s = r >= first.min(); print("squares of FOND placed there: %d, numbers %d to %d; axes of the last places" % (s.sum(), f[s].min(), f[s].max()))
n = [(w_, 45600 // w_) for w_ in range(1, 214) if 45600 % w_ == 0]; print("whole rectangles of 45,600 pixels, nearest to a square last:", n[-3:])
