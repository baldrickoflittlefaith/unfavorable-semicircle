"""odd7.py : the 13 unexplained bytes of the list, solved together with the pulse; control = 13 other bytes started wrong"""
from pulse2 import *
OL = (ODD + 701 - 0) % 767; OL = np.array([27, 30, 33, 36, 39, 40, 41, 42, 43, 46, 694, 697, 700]); assert (BL[[28, 29]] == [13, 10]).all()
def together(Y, places, start, turns=12, ridge=10):
    v = BL.copy().astype(float); v[places] = start; F = np.zeros(767, bool); F[places] = True
    for _ in range(turns):
        P, e = fit([ctx(v)], [Y], ridge=ridge, base=ideal(.9545)); q, sd, m = solve(P, Y, held={i: v[i] for i in np.flatnonzero(~F)}, loop=True); v = q
    return v[places], m, P
if __name__ == "__main__":
    ctx = lambda v: np.r_[v[-LAG:], v, v[:LAG]]; import pulse2; rng = np.random.default_rng(7); C = []
    for a in ((0, "webm", 724.6, 1056., .7841), (1, "webm", 667., 998.5, .7670), (2, "webm", 719.9, 1051.3, .7520), (0, "mp4", 724.6, 1056., .7841)):
        Y = min((fit([ctx(BL)], [y], ridge=100, base=ideal(.9545))[1], i, y) for i, y in enumerate(loop100(*a, p=p) for p in np.arange(-.01, .031, .005)))[2]
        v, m, P = together(Y, OL, BL[OL]); print("CLEAN %d %-4s misfit %.3f: " % (a[0], a[1], m) + " ".join("%.2f" % t for t in v))
        v2, *_ = together(Y, OL, BL[OL] + rng.integers(-3, 4, 13)); print("   started elsewhere:        " + " ".join("%.2f" % t for t in v2), flush=True)
        for sh in range(180, 660, 60):
            pl = (OL + sh) % 767; tr = BL[pl]; w, *_ = together(Y, pl, tr + rng.choice([-3, -2, -1, 1, 2, 3], 13)); C += [(a[0], t, q) for t, q in zip(tr, w)]
        np.savez(os.environ.get("ROUND7_TMP", ".") + "/p100-%d%s.npz" % a[:2], P=P)
    d = np.array([q - t for _, t, q in C]); print("control: %d bytes, rounded right %.3f, RMS %.3f, worst %.2f, within 0.35 %.3f" % (len(d), (abs(d) < .5).mean(), np.sqrt((d**2).mean()), abs(d).max(), (abs(d) < .35).mean()))
