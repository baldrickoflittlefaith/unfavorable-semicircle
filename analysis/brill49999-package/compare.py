"""TEST C of CHECKS.txt: the second package's export rows in BRILL 49999 against the export tables of public Unreal packages.
usage, from the project folder:  B49999=WORK W=10 compare.py HEADS_DIR [more dirs]     HEADS_DIR = beginnings of public files, read as data only"""
import sys, os, struct, numpy as np
dirs = sys.argv[1:]; sys.argv = ["x"]; sys.dont_write_bytecode = True; sys.path[:0] = ["analysis/brill49999-package", "analysis/season15/ue4"]
from chain import *
import uasset
est.x = copy("joined"); R = 623; V = learn(feats(R), R)[1:]; np.save(S + "V622.npy", V)   # row 0 of that grid is still a row of 28
def table(b):
    o = uasset.parse(b); n, e = o["ec"], o["esz"]
    if e != 68 or n < 100: return None, o
    k = min(n, (len(b) - o["eo"]) // 68); return (np.frombuffer(b, "u1", k * 68, o["eo"]).reshape(k, 68).astype("f4") if k >= 100 else None), o
def score(V, C):
    """best shift s: row i of V against row i + s of C"""
    n, m = len(V), len(C); A = V - V.mean(0); B = C - C.mean(0); N = next_fast_len(n + m); g = irfft(rfft(B, N, axis=0) * np.conj(rfft(A, N, axis=0)), N, axis=0).sum(1); a = np.r_[0, np.cumsum((A * A).sum(1))]; b = np.r_[0, np.cumsum((B * B).sum(1))]
    s = np.arange(-(n - 100), m - 100 + 1); lo = np.maximum(0, -s); hi = np.minimum(n, m - s); ov = hi - lo; q = g[s % N] / np.sqrt((a[hi] - a[lo]) * (b[hi + s] - b[lo + s]) + 1); z = q * np.sqrt(ov); k = int(z.argmax()); return float(z[k]), int(s[k]), float(q[k]), int(ov[k])
def fields(V, C, s, rng):
    lo, hi = max(0, -s), min(len(V), len(C) - s); A, B = V[lo:hi], C[lo + s:hi + s]; o = []
    for nm, k in (("class", 0), ("outer", 8), ("name", 12), ("size", 24), ("size", 25), ("offset", 28), ("offset", 29)):
        if B[:, k].std() < 1e-6: o.append(f"{nm}{k} constant"); continue
        r = lambda p: float(np.corrcoef(A[:, k], p)[0, 1]); o.append("%s%d %.2f (shuffled %.2f)" % (nm, k, r(B[:, k]), max(r(B[rng.permutation(hi - lo), k]) for _ in range(200))))
    return "; ".join(o)
if __name__ == "__main__":
    T = {}; seen = none = 0; cnt = []; rng = np.random.default_rng(6)
    for d in dirs:
        for f in sorted(os.listdir(d)):
            if f.endswith(".n"): continue
            seen += 1
            try: t, o = table(open(d + "/" + f, "rb").read())
            except Exception: none += 1; continue
            cnt.append((abs(o["ec"] - 622) + abs(o["ic"] - 90), o["ec"], o["ic"], o["ver"], f[:12]))
            if t is not None: T[f] = t
    print(f"{seen} files, {none} not readable; {len(T)} have rows of 68 and at least 100 of them; nearest by counts (difference, exports, imports, version):", sorted(cnt)[:6], flush=True)
    def rank(V, label):
        r = sorted(((*score(V, t), f) for f, t in T.items()), reverse=True); print(label); [print("   score %.2f, shift %d, correlation %.3f over %d rows, file %s, %d rows" % (*x[:4], x[4][:12], len(T[x[4]]))) for x in r[:8]]; return r
    r = rank(V, "BRILL 49999, second package, 622 rows"); b = r[0]; t = T[b[4]]; print("   the best: own rows shuffled, highest %.2f;" % max(score(V, t[rng.permutation(len(t))])[0] for _ in range(100)), fields(V, t, b[1], rng)); rank(V[::-1], "BRILL 49999 upside down")
    z = np.load(S + "fa8_exports.npz"); rank(z["B"], "BRILL 49999, first package, %d rows" % len(z["B"])); print("   nearest to 52 imports and %d exports:" % len(z["B"]), sorted((abs(c[1] - len(z["B"])) + abs(c[2] - 52), *c[1:]) for c in cnt)[:5])
    f = next(x[4] for x in sorted(cnt) if any(k.startswith(x[4]) for k in T)); f = next(k for k in T if k.startswith(f)); C = T[f]; D = C + rng.normal(0, 23, C.shape); D[:, 1:] = .8 * D[:, 1:] + .2 * D[:, :-1]; rank(D, f"CONTROL, made from {f[:12]} with noise")
