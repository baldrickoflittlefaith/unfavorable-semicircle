"""FEND: 10 pixels a second, 3 frames each; each video is 50,000 frames of content plus 2 spare. First three 99 x 99 charts,
the plane each lies on, what is left over, and the silhouette in the third. Saves fend.npy (every pixel of the series)."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from common import *
F = [f[:50000] for f in fend()]; x = np.concatenate(F); g = np.arange(len(x)); p = (g + 1) // 3; n = p[-1] + 1
P = np.stack([np.bincount(p, x[:, c]) for c in range(3)], 1) / np.bincount(p)[:, None]; np.save(TMP + "/fend.npy", P)
print("pixels", n); r, c = np.mgrid[0:99, 0:99].astype(float); A = np.stack([np.ones(9801), r.ravel(), c.ravel()], 1); out = []
for s in range(3):
    C = P[1 + s * 9801:1 + (s + 1) * 9801].reshape(99, 99, 3); keep = np.ones(9801, bool); Y = C.reshape(-1, 3)
    for _ in range(12):
        K, *_ = np.linalg.lstsq(A[keep], Y[keep], rcond=None); E = Y - A @ K; keep = np.abs(E).max(1) < 12
    M = (A @ K).reshape(99, 99, 3); E = C - M
    print("section", s + 1, "corners", [C[i, j].round().astype(int).tolist() for i, j in ((0, 0), (0, 98), (98, 0), (98, 98))], "\n plane corners", [M[i, j].round().astype(int).tolist() for i, j in ((0, 0), (0, 98), (98, 0), (98, 98))],
          "on plane %.3f" % keep.mean(), "sd there", E.reshape(-1, 3)[keep].std(0).round(2)); np.save(TMP + f"/fendE{s}.npy", E); np.save(TMP + f"/fendC{s}.npy", C)
    out.append(np.concatenate([C / 255, M.clip(0, 255) / 255, np.clip(.5 + E / 12, 0, 1), np.clip(.5 + E / 300, 0, 1)], 1))
save(np.concatenate(out), OUT + "/fend-charts-planes-residuals.png", 4)
P[29404:].round().astype(np.uint8).tofile(TMP + "/fendrest.rgb")
