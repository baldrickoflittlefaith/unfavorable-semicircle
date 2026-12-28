"""Does the beginning of round 7 repeat round 2 as round 6 repeats round 1?  nice PYTHON -B analysis/slim-page/round7.py   (project folder)
The turn is fitted on rounds 1 and 6 only and applied to the first 1,618 frames of round 2. Repeats: the correlation should be near that of round 6 (0.80). Otherwise it is near 0, as for the first frames of rounds 1, 3, 4 and 5."""
import sys; sys.path.insert(0, "analysis/slim-mesh")
from common import joined, turn
import numpy as np
X = joined(); R = 14130; r = lambda k: X[2 + (k - 1) * R:2 + k * R]; f = turn(r(1), r(6)); Z = X[2 + 6 * R:]; n = len(Z); cc = lambda a, b: np.corrcoef((a - a.mean(0)).ravel(), (b - b.mean(0)).ravel())[0, 1]
print("frames of round 7:", n)
for k in range(1, 6): A = f(r(k)[:n]); print("round 7 with round", k, "turned: correlation %.3f, median distance %.1f" % (cc(A, Z), np.median(np.linalg.norm(A - Z, axis=1))))
print("round 6 with round 1, same frames: %.3f" % cc(f(r(1)[:n]), r(6)[:n]))
