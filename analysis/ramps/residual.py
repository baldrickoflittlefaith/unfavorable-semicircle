"""The MOTH chart, what a flat colour ramp leaves over, and the exact time offset of each video."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from model import *
C = np.load(TMP + "/chart.npy"); r, c = np.mgrid[0:99, 0:99].astype(float)
print("corners", [C[i, j].round(1).tolist() for i, j in ((0, 0), (0, 98), (98, 0), (98, 98))])
A = np.stack([np.ones(9801), r.ravel(), c.ravel()], 1); K, *_ = np.linalg.lstsq(A, C.reshape(-1, 3), rcond=None)
E = C - (A @ K).reshape(99, 99, 3); print("plane\n", K.round(4), "\nresidual sd", E.std((0, 1)).round(3), "max", np.abs(E).max((0, 1)).round(2))
q = E - E.mean(1, keepdims=True) - E.mean(0, keepdims=True); print("after row and column means", q.std((0, 1)).round(3))
print("column means R", E.mean(0)[:, 0].round(1).tolist()); print("row means G", E.mean(1)[:, 1].round(1).tolist())
save(np.concatenate([C / 255, np.clip(.5 + E / 6, 0, 1), np.clip(.5 + q / 2, 0, 1)], 1), OUT + "/moth-chart-and-residuals.png", 5)
save(np.concatenate([np.clip(.5 + q[..., k] / 2, 0, 1) for k in range(3)], 1), OUT + "/moth-residual-rgb.png", 5)
for k in map(int, sys.argv[1:]):
    x = moth(k)[:500000].astype(float); res = []
    for o in range(-12, 13): res.append((np.abs(x[::1] - C.reshape(-1, 3)[place(k * 500000 - (834 if k > 47 else 0) + o + np.arange(len(x)))[0]]).max(1).mean(), o))
    print(k, sorted(res)[:3])
