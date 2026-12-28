"""points.py LETTERS.npz KEY.npy OUT.npz [RATE] : the 5,000 points a second of each character. Fits points joined by a held step, a straight line or a cubic curve (Catmull-Rom), at 40 places in the step, by least squares; prints the miss for each rule."""
import sys, numpy as np
from scipy import sparse; from scipy.sparse.linalg import splu
d = np.load(sys.argv[1]); A = d["avg"]; pad = int(d["pad"]); fs = int(d["fs"]); key = np.load(sys.argv[2], allow_pickle=True).item(); G = sorted(key); r = float(sys.argv[4]) if len(sys.argv) > 4 else 5000.; n = int(1.0001390*fs); m0 = 30
def basis(rule, ph):
    t = (np.arange(m0, n-m0)-ph)*r/fs; i = np.floor(t).astype(int); f = t-i; lo = i.min()-1; k = i.max()+3-lo
    if rule == "held": W = [(0, np.ones_like(f))]
    elif rule == "line": W = [(0, 1-f), (1, f)]
    else: W = [(-1, (-f+2*f*f-f**3)/2), (0, (2-5*f*f+3*f**3)/2), (1, (f+4*f*f-3*f**3)/2), (2, (f**3-f*f)/2)]
    R = np.arange(len(t)); B = sparse.csc_matrix((np.concatenate([w for _, w in W]), (np.tile(R, len(W)), np.concatenate([i+o-lo for o, _ in W]))), shape=(len(t), k)); return B, lo
RU = ("held", "line", "cubic"); PH = np.arange(40)/40*fs/r; miss = np.zeros((len(G), 3, len(PH))); val = {}
for b, rule in enumerate(RU):
    for p, ph in enumerate(PH):
        B, lo = basis(rule, ph); Q = splu((B.T@B+1e-6*sparse.eye(B.shape[1])).tocsc()); Y = A[:, pad+m0:pad+n-m0].T.astype(float); V = Q.solve(B.T@Y); e = Y-B@V; miss[:, b, p] = np.sqrt((e**2).mean(0)); val[b, p] = V.T.astype("f4")
print("sign  copies   " + "  ".join("%s: miss (median place) at" % s for s in RU))
P = np.zeros(len(G)); V = []
for g in range(len(G)):
    j = miss[g].argmin(1); print("%-4r %4d   " % (key[G[g]], d["n"][g]) + "   ".join("%.4f (%.4f) %5.2f" % (miss[g, b, j[b]], np.median(miss[g, b]), PH[j[b]]) for b in range(3))); P[g] = PH[j[1]]; V.append(val[1, j[1]][:5005] if val[1, j[1]].shape[0] >= 5005 else val[1, j[1]])
print("median over the characters:", {RU[b]: round(float(np.median(miss[:, b].min(1))), 4) for b in range(3)}); k = min(map(len, V)); np.savez(sys.argv[3], v=np.array([q[:k] for q in V]), place=P, miss=miss)
