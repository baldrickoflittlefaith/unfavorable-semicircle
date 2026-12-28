"""typed_numbers.py BYTES.npy : test 3a of CHECKS.txt. Error model as in analysis/mnat-round2/methods/hull_ml.py (mean, strength and likeness of neighbouring errors, measured on known texts)."""
import sys, numpy as np
b = np.load(sys.argv[1]); Q = 6; KN = "Target K2Node struct object float exec bool false ReturnValue execute NewLocation bSweep InVec".split()+["0, 0, 0"]; K = []
for w in KN:
    p = np.array([len(w)+1, 0, 0, 0, *w.encode(), 0.])
    for i in range(1294, len(b)-len(p)):
        q = b[i:i+len(p)]
        if abs(q-p).mean() < 2.1 and np.sqrt(((q-p)[4:-1]**2).mean()) < 2.1: K.append((i, w))
D = [b[i+4:i+4+len(w)]-list(w.encode()) for i, w in K]; m = np.concatenate(D).mean(); s = np.zeros(Q); c = np.zeros(Q)
for d in D:
    d = d-m
    for q in range(min(Q, len(d))): s[q] += (d[q:]*d[:len(d)-q]).sum(); c[q] += len(d)-q
r = s/c*(1-np.arange(Q)/Q)**.5
def inv(n):
    d = abs(np.subtract.outer(range(n), range(n))); e, V = np.linalg.eigh(np.where(d < Q, r[np.minimum(d, Q-1)], 0)); return np.linalg.inv((V*np.maximum(e, .06*r[0]))@V.T)
def mis(at, t): y = b[at+4:at+4+len(t)]-m-list(t.encode()); return float(y@inv(len(t))@y/len(t))
print("known texts %d, mean error %.2f, strength %.2f" % (len(K), m, r[0]**.5)); kn = np.array([mis(i, w) for i, w in K if 4 <= len(w) <= 7]); print("misfit of known texts of 4 to 7 letters: middle %.2f, 90 %% under %.2f" % (np.median(kn), np.percentile(kn, 90)))
P = [(7653, "-", 0), (18947, "", 0), (12816, "", 1), (13975, "-", 1)]; N = range(1000, 10000)
E = {(at, k): mis(at, sg+str(k)) for at, sg, _ in P for k in N}; pos = {k: (5*E[7653, k]+4*E[18947, k])/9 for k in N}; lim = {k: (4*E[12816, k]+5*E[13975, k])/9 for k in N}
z = sorted((.5*(pos[k-1]+lim[k]), k) for k in N if k > 1000); print("RULE position = limit - 1: first ten limits", [(k, round(e, 2)) for e, k in z[:10]]); print("place of 1500:", 1+[k for _, k in z].index(1500), "of", len(z), "misfit %.2f" % (.5*(pos[1499]+lim[1500])))
for nm, d, k in (("positions", pos, 1499), ("limits", lim, 1500)): o = sorted((v, q) for q, v in d.items()); print(nm, "alone:", [(q, round(v, 2)) for v, q in o[:8]], "place of", k, 1+[q for _, q in o].index(k), "misfit %.2f" % d[k])
print("single places:", {at: round(E[at, 1499+(l)], 2) for at, _, l in P})
