"""calib.py DIR : volume, shift and joining filter, measured where the name stands."""
from names import *
H = np.load(D+"/hits.npy"); T = u16(NAMES[0]); out = []; runs = {}
for r, t0, e, g, b in H[H[:, 2].argsort()[:120]]:
    f = "%05d" % r
    if f not in runs: y = np.load(D+"/src_%s.npz" % f)["y"].astype("f8"); runs[f] = y, start(y)[0]
import solve
for cut in (.95, .954, .957, .96, .964):
    for w in (30, 60, 120):
        o = []
        for r, t0, e, g, b in H[H[:, 2].argsort()[:120]]:
            y, p = runs["%05d" % r]; best = None
            for dp in np.arange(-.15, .151, .05):
                pos = np.arange(12, len(T)-12, 1/3); s = (t0-12+p+dp+pos)/R*4410; h = s.astype(int); q = s-h; z = y[h]*(1-q)+y[h+1]*q; n = np.arange(-12, len(T)+12); K = kernel(pos[:, None]-n[None], cut, w); m = K[:, 12:-12]@T; A = np.c_[m, np.ones(len(m)), K[:, [10, 11, -12, -11]]]; c, *_ = np.linalg.lstsq(A, z, rcond=None); e = np.sqrt(((A@c-z)**2).mean())
                if best is None or e < best[0]: best = (e, c[0], c[1], dp)
            o.append(best)
        o = np.array(o); print("cut %.3f, length %3d: misfit %.3f, volume %.4f (+- %.4f), shift %.2f (+- %.2f), start %.2f" % (cut, w, np.median(o[:, 0]), np.median(o[:, 1]), o[:, 1].std()/np.sqrt(len(o)), np.median(o[:, 2]), o[:, 2].std()/np.sqrt(len(o)), np.median(o[:, 3])), flush=True)
