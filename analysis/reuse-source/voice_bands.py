"""voice_bands.py WORK: the sharper test in narrow bands. s = 0: made from that YouTube version. 1: not made from it. See CHECKS.txt."""
import sys, numpy as np
from scipy.signal import stft
W = sys.argv[1]; AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; R = 44100; EB = [(x, x+80) for x in range(90, 1690, 80)]+[(x, x+400) for x in range(4900, 12900, 400)]; rng = np.random.default_rng(0); I = rng.integers(0, 36, (4000, 36))
S = []
for c in AL:
    z = np.load(f"{W}/line_{c}.npz"); d = {}
    for k in z.files: f, t, X = stft(z[k].astype(float), R, nperseg=2048, noverlap=1024, boundary=None, padded=False); d[k] = X
    S.append(d)
def dist(V, names):
    "for each letter and band: V less each version, that version first brought to V's loudness and phase in the band"
    out = {n: [] for n in names}
    for d in S:
        for n in names: out[n].append([(lambda v, x: v-x*np.vdot(x, v)/np.vdot(x, x))(d[V][b], d[n][b]) for b in [(f >= lo) & (f < hi) for lo, hi in EB]])
    return out
for V, O, Bs, Ts in (("U190", "U94", ("B72", "B94"), ("T", "P")), ("U94", "U190", ("B72", "B94"), ("T", "P")), ("kcU", "kcU2", ("kB0", "kU0b"), ("kcT", "kcP", "kcT0", "kcP0")), ("kcU2", "kcU", ("kB0", "kU0b"), ("kcT", "kcP", "kcT0", "kcP0"))):
    D = dist(V, (O,)+Bs+Ts); dot = lambda n, m: np.array([[np.vdot(x, y).real for x, y in zip(a, b)] for a, b in zip(D[n], D[m])])
    print("==", V)
    for rn, sl in (("90-1,700 Hz", slice(0, 20)), ("4,900-12,900 Hz", slice(20, 40)), ("both", slice(0, 40))):
        for t in Ts:
            w = 1/np.maximum(dot(t, t)*dot(O, O), 1e-30); A = (w*dot(O, t))[:, sl].sum(1); E = (w*np.mean([dot(O, b) for b in Bs], 0))[:, sl].sum(1); r = A[I].sum(1)/E[I].sum(1)
            print("   %-16s %-5s s = %6.3f (%.3f to %.3f) ; yardstick %.1f standard errors above 0 ; letters nearer 0 than 1: %d of 36" % (rn, t, A.sum()/E.sum(), *np.percentile(r, [2.5, 97.5]), E.sum()/E[I].sum(1).std(), (abs(A) < abs(A-E)).sum()))
