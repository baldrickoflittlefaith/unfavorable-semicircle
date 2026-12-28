"""R5b: the repeat of the hues counted in frames and in corners of the list.   nice PYTHON -B analysis/breadth-mixed/lag.py WORK > analysis/breadth-mixed/lag.txt   (after rule.py)"""
import sys; sys.path.insert(0, "analysis/breadth-mixed"); from holds import *; from list import entry
z = np.load(sys.argv[1] + "/rule.npz"); fr, H = z["fr"], z["H"]; en = entry(414, fr); G = np.full(en[-1] + 1, -1); G[en] = H
def eq(X, d): a, b = X[:-d], X[d:]; ok = (a >= 0) & (b >= 0) & (a < 6) & (b < 6); return (a[ok] == b[ok]).mean(), int(ok.sum())
for nm, X, r in (("frames", H, range(1147, 1280)), ("corners", G, range(1300, 1451))):
    v = sorted(((eq(X, d)[0], d) for d in r), reverse=True); print(f"{nm}: best lags", [(d, round(float(s), 3)) for s, d in v[:4]], "middle of all lags", round(float(np.median([s for s, _ in v])), 3), "pairs", eq(X, v[0][1])[1])
v = sorted(((eq(G, d)[0], d) for d in range(300, 12000)), reverse=True); print("corners, lags 300 to 12,000, best:", [(d, round(float(s), 3)) for s, d in v[:14]])
print("best near each multiple of 1,376:", [(n, max((eq(G, d)[0].round(3).item(), d) for d in range(n * 1376 - 12, n * 1376 + 13))) for n in range(1, 9)])
i = np.flatnonzero(fr == 258608)[0]; print("list place of the last changed frame:", int(en[i]), "; of the first corner of ring 0:", 6, "; corners from there to the last changed frame:", int(en[i]) - 5, "= rings x 96:", (en[i] - 5) / 96, "; next frame's place:", int(entry(414, 258609)))
O, Q = table(sys.argv[1])[1:3]; x = np.ptp(Q, axis=1) > 30; ch = np.abs(O - Q).max(1) > 12; b = band[fr]; print("rings with a corner range over 30, frames changed of frames, per 200 rings:", [(int((ch & x & (b // 200 == v)).sum()), int((x & (b // 200 == v)).sum())) for v in range(16)])
print("last 60 rings: changed of frames with range over 20, per 10 rings:", [(int(v), int((ch & (np.ptp(Q, axis=1) > 20) & (b // 10 == v // 10)).sum()), int(((np.ptp(Q, axis=1) > 20) & (b // 10 == v // 10)).sum())) for v in range(2990, 3053, 10)])
