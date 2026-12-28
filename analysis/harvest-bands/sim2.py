"""The addition to Q3 in CHECKS.txt: VP8 quality 9, 10, 11, and the tilt of flat slabs. PYTHON -B analysis/harvest-bands/sim2.py WORK"""
import sys; sys.path.insert(0, "analysis/harvest-bands")
import numpy as np, sim; from squares import pixels
def tilt(x):
    o = []
    for s in (range(45), range(46, 70)): M = np.array([np.minimum(x[r], [255, 255, 16]).mean(0) for r in s]); o += list(np.linalg.lstsq(np.c_[M[:, :2], np.ones(len(M))], M[:, 2], rcond=None)[0][:2] * 114)
    return o
real = pixels()[629:699]; print("real: spreads and roughness %.2f %.2f %.2f; tilt over 114 levels, lower red %.2f green %.2f, upper red %.2f green %.2f" % (*sim.stats(real), *tilt(real))); rng = np.random.default_rng(2)
S = [sim.rows(sim.listed(lambda r, g: a + 0 * r, lambda r, g: b + 0 * r, e=e))[0] for a, b, e in zip(rng.uniform(8.7, 9.7, 5), rng.uniform(10.8, 11.8, 5), rng.uniform(56, 58, 5))]
for q in (9, 10, 11, 14):
    T = []; Y = []
    for p in S: x, same, _ = sim.video(p, sys.argv[1], q, "r"); T.append(sim.stats(x) + tilt(x)); Y.append(same)
    T = np.array(T); print("quality %d: unchanged Y U V" % q, np.mean(Y, 0).round(2), "| lowest", T.min(0).round(2), "| highest", T.max(0).round(2), flush=True)
