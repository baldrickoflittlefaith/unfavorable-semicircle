"""J1 to J3, J6 of CHECKS.txt.  PYTHON -B o_joins.py > o_joins.txt"""
from o_lib import *
rng = np.random.default_rng(1); C = pieces(); N0 = 700                                       # samples left out at each spoilt edge
GAP = STEP-LEN+2*N0; S = int(.15*R); B = bp(C, 250, 3000); LO = resample_poly(bp(C, 20, 200), 1, 60, axis=1); r = R/60; g = int(round(GAP/60)); print("samples a true join hides:", GAP, "=", round(GAP/R, 3), "s; joins", len(JOINS), "known", len(KNOWN), "new", len(NEW))
ED = np.geomspace(100, 3000, 25); NF = 16384; f = np.fft.rfftfreq(NF, 1/R); FL = np.median(np.concatenate([np.array([(b[i:i+4410]**2).mean() for i in range(1024, LEN-6000, 4410)]) for b in B]))
def side(b, c, lo, k, end):
    """features of the 0.15 s before k (end) or after k"""
    s = slice(k-S, k) if end else slice(k, k+S); w = np.hanning(S); X = np.abs(np.fft.rfft(c[s]*w, NF))**2; m = db(np.array([X[(f >= a) & (f < z)].mean() for a, z in zip(ED, ED[1:])])); x = b[s]; h = S//6; e = db(np.array([(x[i*h:(i+1)*h]**2).mean() for i in range(6)]))
    q = (f > 250) & (f < 1700); t = f[q][np.argmax(X[q])]; i = int(k/60); return dict(e=e[-2:].mean() if end else e[:2].mean(), sl=(e[-3:].mean()-e[:3].mean()), m=m-m.mean(), t=12*np.log2(t), l=lo[i-int(.35*r):i] if end else lo[i:i+int(.35*r)])
# linear prediction of the rumble, learnt on all pieces
p = 60; A = np.concatenate([np.lib.stride_tricks.sliding_window_view(l[20:-20], p+g+40) for l in LO])[::7]; X, Y = A[:, :p], A[:, p+g:]; G = np.linalg.solve(X.T@X+1e-3*np.trace(X.T@X)/p*np.eye(p), X.T@Y)
FLd = db(FL)
def feats(a, b):
    lo = float(np.clip(min(a["e"], b["e"])-FLd, 0, 20)/20); y = b["l"][:40]; z = a["l"][-p:]@G
    return [abs(a["e"]-b["e"])/10, np.corrcoef(a["m"], b["m"])[0, 1], min(abs(a["t"]-b["t"]), 12)/12*lo, lo, like(y, z), abs(a["e"]+a["sl"]/3-b["e"])/10, a["sl"]*b["sl"]/100]
cuts = {j: [int(LEN*u) for u in (.2, .32, .44, .56, .68, .8)] for j in range(100)}; EN = {(j, i): side(B[j], C[j], LO[j], k-GAP//2, True) for j in cuts for i, k in enumerate(cuts[j])}; BE = {(j, i): side(B[j], C[j], LO[j], k+GAP-GAP//2, False) for j in cuts for i, k in enumerate(cuts[j])}
def data(js, m=5): 
    K = [(j, i) for j in js for i in range(6)]; x = [feats(EN[k], BE[k]) for k in K]; y = [1]*len(K)
    for k in K:
        for _ in range(m):
            while (o := K[rng.integers(len(K))])[0] == k[0]: pass
            x.append(feats(EN[k], BE[o])); y.append(0)
    return np.nan_to_num(np.array(x)), np.array(y)
def fit(x, y, lam=1e-2):
    mu, sd = x.mean(0), x.std(0)+1e-9; Z = np.c_[(x-mu)/sd, np.ones(len(x))]; w = np.zeros(Z.shape[1]); c = np.where(y == 1, .5/(y == 1).mean(), .5/(y == 0).mean())
    for _ in range(30): q = 1/(1+np.exp(-Z@w)); H_ = (Z*(c*q*(1-q))[:, None]).T@Z/len(Z)+lam*np.eye(len(w)); w -= np.linalg.solve(H_, Z.T@(c*(q-y))/len(Z)+lam*w)
    return lambda v: np.c_[(np.nan_to_num(v)-mu)/sd, np.ones(len(v))]@w, w
auc = lambda a, b: float((np.searchsorted(np.sort(b), a, "left")+np.searchsorted(np.sort(b), a, "right")).mean()/2/len(b))
fold = np.arange(100)%5; rng.shuffle(fold); s1, s0, names = [], [], ["step in loudness", "likeness of spectrum", "tone distance", "loud on both sides", "rumble carried across", "step after slope", "slopes"]; per = []
for q in range(5):
    m, w = fit(*data(np.flatnonzero(fold != q))); x, y = data(np.flatnonzero(fold == q)); v = m(x); s1 += v[y == 1].tolist(); s0 += v[y == 0].tolist(); per.append([auc(x[y == 1, c], x[y == 0, c]) for c in range(7)])
print("J1 area, pieces left out: %.3f"%auc(np.array(s1), np.array(s0)), "| single measures:", {n: round(float(v), 2) for n, v in zip(names, np.mean(per, 0))})
m, w = fit(*data(range(100)))
en = {i: side(B[SEQ[i]], C[SEQ[i]], LO[SEQ[i]], LEN-N0, True) for i in range(101) if SEQ[i] >= 0}; be = {i: side(B[SEQ[i]], C[SEQ[i]], LO[SEQ[i]], N0, False) for i in range(101) if SEQ[i] >= 0}
F = sorted(en); ix = {i: n for n, i in enumerate(F)}; T = np.array([[feats(en[a], be[b]) for b in F] for a in F]); M = m(T.reshape(-1, 7)).reshape(len(F), len(F)); np.save(W/"o_pairs.npy", M); np.save(W/"o_pairfeats.npy", T)
def test(js, name, d=1, n=20000):
    a = np.array([ix[i] for i in js if i+d in ix]); b = np.array([ix[i+d] for i in js if i+d in ix]); v = M[a, b].mean(); r_ = np.array([M[a, rng.permutation(b)].mean() for _ in range(n)]); print(f"J2 {name}: {len(a)} pairs, mean score {v:.3f}, wrong {r_.mean():.3f} +- {r_.std():.3f}, z {(v-r_.mean())/r_.std():.2f}, share of wrong assignments as high {(1+(r_ >= v).sum())/(n+1):.5f}"); return v
test(NEW, "76 new joins"); test(KNOWN, "22 known joins"); test(JOINS, "all 98")
back = [i+1 for i in NEW]; test(back, "control, new joins backwards", -1); test(NEW, "control, two files apart", 2); test(NEW, "control, three files apart", 3)
for c, n in enumerate(names):
    a = np.array([ix[i] for i in NEW]); t = T[:, :, c]; v = t[a, a+1].mean(); r_ = np.array([t[a, rng.permutation(a+1)].mean() for _ in range(4000)]); print(f"   single measure, new joins, {n}: z {(v-r_.mean())/r_.std():+.2f}")
rk = {}
for i in JOINS: v = M[ix[i]].copy(); v[ix[i]] = -99; rk[i] = 1+int((v > v[ix[i+1]]).sum())
for n, js in (("known", KNOWN), ("new", NEW)): x = np.array([rk[i] for i in js]); print(f"J3 {n}: middle rank {np.median(x)} of 98; in the first 5: {(x <= 5).sum()} of {len(x)}, by chance {len(x)*5/98:.1f}; first: {(x == 1).sum()}, by chance {len(x)/98:.1f}")
print("   new joins in the first 5 (file, next file, pieces, rank):", [(i, i+1, SEQ[i]+1, SEQ[i+1]+1, rk[i]) for i in NEW if rk[i] <= 5]); open(W/"o_ranks.txt", "w").write("\n".join(f"{i}\t{rk[i]}" for i in JOINS))
for i in (0, 10, 12, 100): e = [round(float(1e4*np.sqrt((C[SEQ[i]][k:k+441]**2).mean())), 1) for k in list(range(0, 3000, 441))+list(range(LEN-3087, LEN-400, 441))]; print(f"J6 file {i}, piece {SEQ[i]+1}: level in steps of 0.01 s, first 7 and last 7 (1 = 0.0001 of full scale):", e[:7], e[7:])
