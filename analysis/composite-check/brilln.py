"""N* BRILL, 1200 x 4: is a pixel one place of five seconds, or some other step of the video? Each row is looked for in the frames, taken at steps of 10 to 200 frames.
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/brilln.py > analysis/composite-check/brilln.txt"""
import sys; sys.path.insert(0, "analysis/composite-check")
from native import *
P, ok = pic(D + "BRILLN_composite.png"); x = rgb("one-offs/n-brill.rgb"); print("video", len(x), "frames; picture", P.shape, "average colour", P.mean((0, 1)).round(1), "video", x.mean(0).round(1), "see-through", (~ok).sum(), "lengths of equal runs in row 0", np.diff(np.flatnonzero(np.r_[True, np.abs(np.diff(P[0], axis=0)).max(1) > 2, True]))[:30].tolist())
print("first 12 pixels", P[0, :12].astype(int).tolist(), "\nplaces", np.stack([np.median(x[i * 125:i * 125 + 125], 0) for i in range(12)]).astype(int).tolist())
R = []
for k in range(8):
    Q = turn(P, k)
    if Q.shape[1] < 100: continue
    for st in np.r_[np.arange(10, 126, 1), 130:201:5, 120:130:.1]:
        V = bright(x[np.minimum((np.arange(int(len(x) / st)) * st + st / 2).astype(int), len(x) - 1)])
        if len(V) < 1300: continue
        F = Finder(V)
        for r in range(4):
            for a in (0, 400, 800):
                q = F.scores(bright(Q[r, a:a + 400])); 
                if q is None: continue
                i = int(np.argmax(np.abs(q))); R.append((abs(float(q[i])), float(q[i]), TURNS[k], round(float(st), 2), r, a, i))
R.sort(reverse=True)
for r in R[:14]: print("  ", r)
