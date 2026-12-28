"""hs_share.py WORK: how much of ZUFCHO's own error is in the other copies of the handshake? See CHECKS.txt, share test. Uses hs_step.py's loading and lining up."""
import sys, numpy as np
exec(open("analysis/reuse-source/hs_step.py").read().split('if __name__')[0])
from scipy.signal import stft
X["ZUFCHO 16-bit > 64k > 72k"] = (chain(cut16*.88, ["64k", "72k"]), 0, 1); X["ZUFCHO 16-bit > 32k > 72k"] = (chain(cut16*.88, ["32k", "72k"]), 0, 1); X["CAB > 64k > 72k"] = (chain(cc, ["64k", "72k"]), 0, .5); X["CAB > 32k > 72k"] = (chain(cc, ["32k", "72k"]), 0, .5); X["DUAL > 64k > 72k"] = (chain(dd, ["64k", "72k"]), .5, 1); X["DUAL > 32k > 72k"] = (chain(dd, ["32k", "72k"]), .5, 1)
E = [60, 120, 250, 400, 600, 850, 1200, 1700, 2400, 3300, 4500]
def spec(x, h): u = H0+int((0 if h == "first" else .5)*R); f, t, S = stft(x[u:u+R//2-1], R, nperseg=1024, noverlap=512, boundary=None, padded=False); return f, S
def lined(nm, h): x, a, b = X[nm]; u, v = (0, .5) if h == "first" else (.5, 1); return None if u < a or v > b else spec(lineup(x, int(u*R), int(v*R)-1)[0], h)[1]
rng = np.random.default_rng(0)
for h, Os in (("first", ("CAB",)), ("second", ("HARVEST", "DUAL"))):
    f, SZ = spec(Z, h)
    for O in Os:
        SO = lined(O, h); print("== %s half, against %s" % (h, O))
        for nm in X:
            if nm == O: continue
            S = lined(nm, h)
            if S is None: continue
            A = np.zeros((S.shape[1], 2)); per = []
            for lo, hi in zip(E, E[1:]):
                b = (f >= lo) & (f < hi); z, o, s = SZ[b], SO[b], S[b]; m = (z+o)/2; o = o*np.vdot(o, z)/np.vdot(o, o); m = (z+o)/2; s = s*np.vdot(s, m)/np.vdot(s, s)
                d = z-o; r = s-o; A[:, 0] += (d.conj()*r).real.sum(0); A[:, 1] += (abs(d)**2).sum(0); per.append((d.conj()*r).real.sum()/(abs(d)**2).sum())
            bs = [(lambda i: A[i, 0].sum()/A[i, 1].sum())(rng.integers(0, len(A), len(A))) for _ in range(2000)]
            print("  %-30s c %.2f (%.2f to %.2f)  by pitch %s" % (nm, A[:, 0].sum()/A[:, 1].sum(), *np.percentile(bs, [2.5, 97.5]), " ".join("%.2f" % p for p in per)))
