"""fingerprint.py EXPORTS.pkl PIECES : the low bytes of the sizes of every piece read from ⊕BELT, slid along the export tables of all held packages. Rows whose size equals the one before are not counted. Control: the piece upwards."""
import sys, glob, pickle, numpy as np
E = pickle.load(open(sys.argv[1], "rb")); T = [(f, v[0][2] if len(v[0]) > 2 else 0, v[1], v[4][:, 5]) for f, v in E.items() if v[4] is not None and len(v[4]) >= 20]
big = np.concatenate([np.r_[s & 255, np.full(400, 999)] for *_, s in T]).astype(int); own = np.concatenate([np.full(len(s)+400, i) for i, (*_, s) in enumerate(T)]); new = np.r_[True, big[1:] != big[:-1]]
print("tables", len(T), "rows", len(big)-400*len(T))
def best(q, tol=4):
    n = len(q); N = len(big)-n; hit = np.zeros(N, "i2"); cnt = np.zeros(N, "i2")
    for i in range(n): b = big[i:i+N]; u = new[i:i+N] & (b < 999); cnt += u; hit += u & (abs((b-q[i]+128) % 256-128) <= tol)
    z = (hit-cnt*.036*(2*tol+1)/9.)/np.sqrt(np.maximum(cnt, 1)*.036)*(cnt >= 15); k = z.argmax(); return float(z[k]), int(hit[k]), int(cnt[k]), T[own[k]][1], T[own[k]][0][:8]
for f in sorted(glob.glob(sys.argv[2]+"/*.npz")):
    r = np.load(f); q = np.round(r["O"][:, 0]).astype(int)
    if len(q) < 18: continue
    print(f.split("/")[-1][:-4], "rows", len(q), "best (score, rows that agree, rows compared, version, file)", best(q), "| upwards", best(q[::-1])[:3], flush=True)
