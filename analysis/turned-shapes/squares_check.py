"""STEM's later squares: are they real, or video noise?  A real square turns with the rounds.  Compares half diagonals between rounds, turned back, not turned, and slid by some squares.
nice PYTHON -B analysis/turned-shapes/squares_check.py > analysis/turned-shapes/squares_check.txt"""
import sys; sys.path.insert(0, "analysis/turned-shapes"); from common import *
P = raw("one-offs/stem").astype(float); n = len(P) // 6; g = P[:n * 6].reshape(n, 6, 3); R = 49032; F = np.stack([g[:, 0], g[:, 1], g[:, 2], g[:, 4], g[:, 5]], 1)
C = lambda a, b: float(np.corrcoef(a.ravel(), b.ravel())[0, 1])
for nm, w in (("diagonal, 1st minus 3rd", (1, 0, -1, 0, 0)), ("diagonal, 2nd minus 4th", (0, 1, 0, -1, 0)), ("closing, 1st minus 5th", (1, 0, 0, 0, -1))):
    h = np.tensordot(F, w, (1, 0)); out = []
    for k in (1, 2):
        A, B = F[7:R], F[7 + k * R:(k + 1) * R]; r = fit(A.mean(1), B.mean(1))["r"]; a, b = h[7:R], h[7 + k * R:(k + 1) * R]; out.append((round(C(a, b @ r), 3), round(C(a, b), 3), [round(C(a[:-s], (b @ r)[s:]), 3) for s in (1, 2, 16, 500)]))
    print(nm, "| spread %.2f levels |" % h[7:].std(), "rounds 1-2 and 1-3: (turned back, not turned, turned back but slid by 1, 2, 16, 500 squares)", out)
Q = F[7:R]; print("5th to 1st %.3f, 1st to 3rd %.3f, 2nd to 4th %.3f, 1st to 2nd %.3f (mean distance, all squares, none left out)" % tuple(np.linalg.norm(Q[:, i] - Q[:, j], axis=1).mean() for i, j in ((4, 0), (0, 2), (1, 3), (0, 1))))
print("the same by part of the round:", *[(a, [round(float(np.linalg.norm(Q[a:a + 4000, i] - Q[a:a + 4000, j], axis=1).mean()), 2) for i, j in ((4, 0), (0, 2), (1, 3))]) for a in range(0, 49000, 4000)], sep="\n  ")
