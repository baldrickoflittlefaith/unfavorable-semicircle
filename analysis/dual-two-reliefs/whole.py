"""Pair 1 sent whole, in parts of 50,000 points, against the short cut.  PYTHON -B whole.py SCRATCH KIND PART | join     PART 0 to 11 or so"""
import glob, sys, time
from common import *

W, kind, part = sys.argv[1:4]
P = np.load(f"{W}/{kind}-1.npz")["P"].astype(float)
N = 50001
if part != "join":
    k = int(part)
    a = max(k * N - 300, 0)                 # 300 points of run-in, thrown away
    p = P[a:(k + 1) * N]
    if k * N >= len(P):
        sys.exit("no such part")
    t = time.time()
    got, kb = film(p, W, 50 + k)
    np.save(f"{W}/whole-{kind}-{k:02d}.npy", got[k * N - a:].astype(np.float32))
    print(kind, k, "%.1f kbit/s, %.0f s" % (kb, time.time() - t), flush=True)
else:
    q = np.concatenate([np.load(f) for f in sorted(glob.glob(f"{W}/whole-{kind}-*.npy"))])
    assert len(q) == len(P)
    m = measure(whole(q))
    cut = measure(whole(P + np.load(f"{W}/{kind}-1.npz")["e"]))
    a, b = m[2][1], cut[2][1]
    print(kind, "pair 1, sent whole: miss of points %.2f levels (rms), different points %d, double area along blue %d (largest %d), red %d, green %d, held-out points over 6 levels inside %.4f" % (np.sqrt(((q - P) ** 2).sum(1).mean()), len(np.unique(whole(q), axis=0)), a, m[2][2], m[0][1], m[1][1], held_out(whole(q))))
    print("   short cut: %d, red %d, green %d. Allowed difference %.0f, found %d: %s" % (b, cut[0][1], cut[1][1], max(100, .25 * max(a, b)), abs(a - b), "holds" if abs(a - b) <= max(100, .25 * max(a, b)) else "FAILS"))
