"""P1: the added error in blue that brings two uses of a chart point to 3.35 levels, and P1's chart with it.  PYTHON -B noise.py WORK"""
from plant import *; W = sys.argv[1]; Z = np.load(f"{W}/P1-sent.npz"); c = Z["c"].astype(float); s = 0
while True:
    sd = np.array([1.39, .83, s]); P, d = chart(W, "P1", c, sd, int(Z["seed"]))
    if d >= 3.35: break
    s = round(s + .05, 2)
np.save(f"{W}/noise.npy", sd); f = fend()[0]; print("FEND's chart: two uses differ by %.2f | P1 without added error %.2f | with %s: %.2f" % (net(f)[1], net(c[:CH])[1], sd, d))
def err(c, P): T = chartframes(P); e = c - T; e = e[abs(e).max(1) < 20]; return e.std(0).round(2)
e = np.random.default_rng(int(Z["seed"]) + 1000).normal(0, 1, (CH, 3)) * sd; print("errors of a frame against the averaged chart, red green blue: FEND", err(f, net(f)[0]), "| P1", err(np.rint(c[:CH] + e), P))
