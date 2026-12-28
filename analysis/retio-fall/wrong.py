"""wrong.py RECORD SCRATCH > wrong.txt : 2d. Right and wrong courses scored as in step 1a: share of the log spectrogram explained in blocks of 4 s that were not used for the fit."""
import sys; from undo import half, wrong_courses; W = sys.argv[2]; sys.argv = ["course.py", W]
import course as C, numpy as np
L = C.cells(np.abs(C.z["Z"] * C.z["G"]) ** 2); Y = C.cells(np.abs(C.z["Y"]) ** 2); blk = (C.T // 4).astype(int)
for a, b in ((4, 92), (96, 200), (4, 200)):
    k = (C.T > a) & (C.T < b)
    for n, S in (("layer", L), ("record alone", Y)): print("%d to %d s, %-12s " % (a, b, n) + "; ".join("%s %.4f" % (m, C.held(S[:, k], c(C.T[k]), blk[k])) for m, c in wrong_courses.items())); sys.stdout.flush()
