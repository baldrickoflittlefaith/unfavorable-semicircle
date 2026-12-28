"""compare.py WORK UNSTRETCHED : 0.5 s pieces (up to 30 a sound) of FORM restored, CRIMP's right side and every season 15 clip slid over all the others, forwards and reversed. Then the whole widths two sounds share, against widths moved by 1 to 5 samples."""
import sys, numpy as np; from scipy.fft import rfft, irfft; from judge import *; from measure import blocks
W, U = sys.argv[1:]; SR = 44100; n = SR//2; X = {}; wd = {}
for f in ("form0", "form1", "form2"): X[f] = [np.load(f"{U}/{f}.npy", mmap_mode="r")[0]]; wd[f] = np.load(f"{W}/m/restored_{f}.npz")
c = np.load(W+"/crimp.npy"); X["CRIMP right"] = [c[1]]; L6 = [l.rstrip("\n").split("\t") for l in open("../sound-files/items.tsv")]; path = {l.split("\t")[0]: l.rstrip("\n").split("\t")[4] for l in open("../depth-elsewhere/list.tsv")}
for l in L6:
    if " s15 " in l[5]: x = np.concatenate([a for t, sr, a in blocks(path[l[0]], 1)], 1); x = x[:, 1600:]; k = np.flatnonzero(np.abs(x).max(0) > .02)[-1]+1; X["s15 "+l[0]] = [y[:k] for y in x][:1 if len(x) == 1 or np.abs(x[0]-x[1]).max() < 1e-3 else 2]; wd["s15 "+l[0]] = np.load(f"{W}/all/{l[0]}.npz")
P = {}
for k, v in X.items():
    q = []
    for x in v:
        for a in np.unique(np.linspace(0, max(len(x)-n, 0), min(30, max(1, len(x)//n))).astype(int)):
            y = np.array(x[a:a+n], float); y -= y.mean()
            if y.std() > 5e-3 and len(y) > 4000: q.append(y)
    P[k] = q
def best(ps, x):
    """highest correlation of each piece anywhere in x"""
    N = 1 << 21 if len(x) > 2e6 else 1 << int(np.ceil(np.log2(len(x)+n))); o = np.zeros(len(ps)); F = [np.conj(rfft(p.astype("f4"), N)) for p in ps]
    for s in range(0, max(len(x)-n, 1), N-n):
        y = np.array(x[s:s+N], float); y -= y.mean(); Y = rfft(y.astype("f4"), N); c = np.r_[0, np.cumsum(y*y)]; m1 = np.r_[0, np.cumsum(y)]
        inv = {}
        for i, p in enumerate(ps):
            L = len(p); m = len(y)-L+1
            if m < 1: continue
            if L not in inv: e = c[L:]-c[:-L]-(m1[L:]-m1[:-L])**2/L; inv[L] = np.where(e > L*2.5e-5, 1/np.sqrt(np.maximum(e, 1e-9)), 0).astype("f4")
            o[i] = max(o[i], (irfft(Y*F[i], N)[:m]*inv[L]).max()/np.sqrt((p*p).sum()))
    return o
R = []
for a in P:
    if not P[a]: continue
    for b in X:
        if a == b or a[:4] == b[:4] == "form": continue           # the FORMs were compared in analysis/unstretched
        f = max(best(P[a], x).max() for x in X[b]); r = max(best([p[::-1] for p in P[a]], x).max() for x in X[b]); R.append((f, r, a, b)); print(a, b, round(f, 2), round(r, 2), file=sys.stderr, flush=True)
R.sort(reverse=True); print(len(R), "pairs. Highest reversed score:", "%.2f"%max(r[1] for r in R)); print("SAME (0.5 or more, and 0.1 over the best reversed one of the pair):"); [print("  %s in %s: %.2f, reversed %.2f"%(a, b, f, r)) for f, r, a, b in R if f >= .5 and f >= r+.1]
print("next best, not over their reversed pieces:"); [print("  %s in %s: %.2f, reversed %.2f"%(a, b, f, r)) for f, r, a, b in [q for q in R if not (q[0] >= .5 and q[0] >= q[1]+.1)][:8]]
def whole(D):
    o = set()
    for s in sides(D):
        for k in ("rows1_", "rowsq_"): r = D[k+s]; w = r[(r[:, 2] >= .3) & (r[:, 1] > 0), 1]*SR; m, z = once(w, lambda a: .3); g = np.abs(m-np.round(m)) <= .03; o |= set(np.round(m[g]).astype(int).tolist())
    return o
S = {k: whole(D) for k, D in wd.items()}; F = S["form0"] | S["form1"] | S["form2"]; print("whole widths of FORM up to 300:", sorted(x for x in F if x <= 300), "| multiples of 4: %d of %d (luck 1 in 4)"%(sum(x % 4 == 0 for x in F), len(F)), "| of 8:", sum(x % 8 == 0 for x in F))
print("season 15's whole widths:", {k[4:]: sorted(v)[:14] for k, v in S.items() if k[0] == "s" and v}); s15 = set().union(*[v for k, v in S.items() if k[0] == "s"]); print("shared with FORM:", sorted(F & s15), "| moved by 1 to 5 samples:", [len(F & {x+d for x in s15}) for d in (-5, -4, -3, -2, -1, 1, 2, 3, 4, 5)])
x = c[1][int(5*SR):int(60*SR)]; hi = x > (np.percentile(x, 1)+np.percentile(x, 99))/2; e = np.flatnonzero(np.diff(hi.astype(int))); d = np.diff(e); up = d[::2] if hi[e[0]+1] else d[1::2]; dn = d[1::2] if hi[e[0]+1] else d[::2]; print("CRIMP right: high for", np.percentile(up, [10, 50, 90]), "samples, low for", np.percentile(dn, [10, 50, 90]), "| 2,646 = 60 ms, 882 = 20 ms, 1,764 = 40 ms")
