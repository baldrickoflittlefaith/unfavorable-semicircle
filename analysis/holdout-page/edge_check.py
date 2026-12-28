"""edge_check.py SOUND.f32 LETTERS.npz KEY.npy KINDS.npz : where does each noise begin in its average? Taken from the sound itself: copies of one noise differ before its first sample (other neighbours) and agree after it. The first sample is where the logarithm of the scatter splits best into two levels.
Decides the sign in one_cut.py: the start must move with minus of."""
import sys, numpy as np
x = np.memmap(sys.argv[1], "<f4", "r"); d = np.load(sys.argv[2]); key = np.load(sys.argv[3], allow_pickle=True).item(); lab = np.load(sys.argv[4])["lab"]; pos = d["pos"]; n = len(d["avg"])
D = np.diff(pos); ok = np.isfinite(D); a, c, D = lab[:-1][ok], lab[1:][ok], D[ok]; r = np.arange(len(D)); X = np.zeros((len(D)+1, 2*n)); X[r, a] = 1; X[r, n+c] += 1; X[r, n+a] -= 1; X[-1, n:] = 1; of = np.linalg.lstsq(X, np.r_[D, 0], rcond=None)[0][n:]
o = []
for g in range(n):
    q = [i for i in np.flatnonzero(lab == g) if np.isfinite(pos[i]) and pos[i] > 100]
    if len(q) < 24: continue
    sd = np.array([x[int(round(pos[i]))-40:int(round(pos[i]))+40] for i in q[:300]]).std(0); v = np.log(sd); k = min(range(20, 60), key=lambda j: v[:j].var()*j+v[j:].var()*(80-j)); o.append((key[g], k-40, of[g]))
e = np.array([v[1] for v in o]); f = np.array([v[2] for v in o]); print("noise: first sample after the scatter falls, counted from the grid of the average; of"); print("  ".join("%r %d %+.2f" % v for v in o)); z = np.array([v[0] in "yucklAT" for v in o])
for w, u in (("start + of", e+f), ("start - of", e-f)): m = np.median(u); print("%s: middle %.2f; within 0.7 sample of it: %d of %d noises with 24 copies or more, and %d of the %d whose of differs from the usual -0.68 by a sample or more (y u c k l A T)" % (w, m, (abs(u-m) < .7).sum(), len(o), (abs(u-m) < .7)[z].sum(), z.sum()))
