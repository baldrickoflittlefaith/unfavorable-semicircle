"""The score of every block at every source place (right, left), highest of nine shifts; kept outside the project.   PY scores.py WORK"""
from common import *; from scipy.signal import butter, sosfiltfilt
src = open(H + "/library.py").read(); exec(src[src.index("F = np"):src.index("banks =")].replace("SH = np.arange(-2, 2.01, .25)", "SH = np.arange(-1, 1.01, .25)"))
for off, nm in ((0, "a"), (.9104, "b")):
    D = bank(F, off)[0]
    for side in (1, 0):
        S = np.zeros((2, NB, len(ms)), "f4")
        for v in pieces(side):
            for d in (0, 1): np.maximum(S[d], v[d] @ D.T, out=S[d])
        np.save(W + f"S{nm}{side}.npy", S.astype("f2")); del S
np.save(W + "ms.npy", ms); print(ms[0], ms[-1])
