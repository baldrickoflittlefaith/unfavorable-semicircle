"""points.py ASM.npz PACKAGE START OUT.tsv : the source bytes (points, 0.2708476 a number) under the decoded numbers. PACKAGE, START: a public Blueprint package and its byte at point 0; only its stretch for points 3,760 to 4,880 is used, to measure the curve between points. Prints the test on known bytes that were not used for the curve."""
import sys, numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsqr
d = np.load(sys.argv[1]); x, h = d["x1"], d["h1"]; b = np.fromfile(sys.argv[2], "i1").astype(float); s0 = int(sys.argv[3]); T = 1/.2708476; t = np.arange(len(x)); act = np.isfinite(h) & ((t < 26250) | ((t > 32560) & (t < 39950))); HH, Q = 16, 8
z = np.convolve(np.where(act, np.clip(np.nan_to_num(h), -50, 95), 0)*np.exp(-1j*np.pi/T*t), np.hanning(31), "same"); phase = (-np.angle(np.sum(z**2))/2*T/np.pi) % T
def learn(sel):
    tt = t[sel]; y = x[sel]; u = (tt-phase)/T; i = np.floor(u).astype(int); f = u-i; M = np.zeros((len(tt), HH*Q+2)); M[:, -1] = 1; n = np.arange(len(tt))
    for o in range(-HH+1, HH+1): z = abs(f-o)*Q; j = np.clip(np.floor(z).astype(int), 0, HH*Q-1); a = z-j; v = b[s0+i+o]*(abs(f-o) <= HH); np.add.at(M, (n, j), v*(1-a)); np.add.at(M, (n, j+1), v*a)
    base = (tt % 1250.23 >= 4)*1.; w = base
    for _ in range(8): W = w[:, None]*M; k = np.linalg.solve(W.T@W+3e-4*np.eye(M.shape[1])*np.trace(W.T@W)/M.shape[1], W.T@(w*y)); e = y-M@k; sd = 1.48*np.median(abs(e)); w = base/np.sqrt(1+(e/2.5/sd)**2)
    return k, sd
def solve(k, sd, sb=45., mean=20.):
    ok = np.isfinite(x) & ((t < 26400) | ((t > 32510) & (t < 40000))) & (t % 1250.23 > 4); tt = t[ok]; y = x[ok]-k[-1]; u = (tt-phase)/T; i = np.floor(u).astype(int); f = u-i; n0 = i.min()-HH; NP = i.max()+2*HH-n0; w = np.ones(len(tt)); R, C, V = [], [], []
    for o in range(-HH+1, HH+1): z = abs(f-o)*Q; j = np.clip(np.floor(z).astype(int), 0, HH*Q-1); a = z-j; R.append(np.arange(len(tt))); C.append(i+o-n0); V.append((k[j]*(1-a)+k[j+1]*a)*(abs(f-o) <= HH))
    M = sparse.csr_matrix((np.concatenate(V), (np.concatenate(R), np.concatenate(C))), shape=(len(tt), NP)); p = np.zeros(NP)
    for _ in range(5): p = lsqr(sparse.vstack([sparse.diags(w/sd)@M, sparse.identity(NP)/sb]), np.r_[w*y/sd, np.full(NP, mean/sb)], iter_lim=150, x0=p)[0]; e = y-M@p; w = 1/np.sqrt(1+(e/2.5/sd)**2)
    P = np.full(NP+n0+1, np.nan); q = np.unique(i); P[q] = p[q-n0]; return P
fin = np.isfinite(x); S = lambda a, c: fin & (t > a*T) & (t < c*T)
for nm, s, q in (("curve from the first half, bytes of the second", S(3760, 4320), np.arange(4330, 4875)), ("curve from the second half, bytes of the first", S(4320, 4880), np.arange(3765, 4310))):
    P = solve(*learn(s))[q]; g = np.isfinite(P); e = (P-b[s0+q])[g]; print(nm+": error %.1f units; likeness %.3f" % (e.std(), np.corrcoef(P[g], b[s0+q][g])[0, 1]))
P = solve(*learn(S(3760, 4880)))[:10836]
open(sys.argv[4], "w").write("# HOLDOUT, the bytes behind the sound as read (signed, wrong by about 10 units; nan = in a gap or silent). Reconstruction of this project, points.py.\n"+"".join("%d\t%.0f\n" % q for q in enumerate(P)))
