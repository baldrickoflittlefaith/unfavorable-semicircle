"""Test 3, the new mark: every pair against pictures of the same roughness without shapes.   PY -B analysis/rerun-pictures/t3_luck.py GALLERY.npz EL.npz RIA.npz LEE.npz ROUNDS OUT.tsv
The measure is that of analysis/blends/12_similarity.py, whose functions are read from the file itself."""
import sys, itertools, csv, numpy as np
src = open("analysis/blends/12_similarity.py").read(); head, rest = src.split("B={k:pads"); G, EL, RIA, LEE, N0, OUT = sys.argv[1:7]; N0 = int(N0)
sys.argv = ["x", G, EL, RIA, LEE, "analysis/cab-mul/data/cab_bw.npy", "analysis/cab-mul/data/meta.npz", OUT]; exec(head)      # P, shrink, pads, rf, ir, T
NEW = ["EL", "RIA", "LEE", "CAB", "MUL", "S16", "S17", "FMI", "REVI", "STRAND", "BRING"]; r = np.random.default_rng(11)
def one(Pi, Bj):
    best = -1; P1, P2, Q1, n1 = Bj; C = lambda a, b: ir(a * np.conj(b))
    for s in (48, 40, 32, 25):
        t = shrink(Pi, s)
        for o in range(8):
            u = np.rot90(t, o // 2)[:, ::-1 if o % 2 else 1]; p, p2, q, n = pads(u); c = np.maximum(C(Q1, q), .5); sx, sy = C(P1, q), C(Q1, p); cv = C(P1, p) - sx * sy / c; vx = C(P2, q) - sx ** 2 / c; vy = C(Q1, p2) - sy ** 2 / c
            w = np.where((c >= .4 * min(n, n1)) & (c > 60) & (vx > .05 * c) & (vy > .05 * c), cv / np.sqrt(np.maximum(vx * vy, 1e-6)), 0); best = max(best, float((np.arctanh(np.clip(np.abs(w), 0, .999)) * np.sqrt(c)).max()))
    return best
def noise(a):
    m = np.isnan(a); v = np.where(m, np.nanmean(a), a); f = np.fft.rfft2(v - v.mean()); w = np.fft.rfft2(r.normal(size=v.shape)); x = np.fft.irfft2(np.abs(f) * w / np.maximum(np.abs(w), 1e-9), v.shape); x[m] = np.nan; return x
def score(Q, pairs):
    B = {k: pads(shrink(v, 48)) for k, v in Q.items()}; return np.array([max(one(Q[i], B[j]), one(Q[j], B[i])) for i, j in pairs])
# planted: windows of BRILL covering 60 to 100% of it, in the shape of each new picture, turned at random
K = "FULLBRILL" if "FULLBRILL" in P else "BRILL"; X = {}; brill = P[K]
for k in ("FMI", "REVI", "STRAND", "BRING"):
    h, w = P[k].shape
    for e in range(8):
        big = r.uniform(.6, 1) * 1000; H, W = int(big * h / max(h, w)), int(big * w / max(h, w)); y, x = r.integers(0, 1001 - H), r.integers(0, 1001 - W); c = brill[y:y + H, x:x + W]; yi, xi = np.arange(H) * h // H, np.arange(W) * w // W; s = np.zeros((h, w)); n = s.copy(); np.add.at(s, (yi[:, None], xi[None]), c); np.add.at(n, (yi[:, None], xi[None]), 1); c = s / n
        c = np.where(np.isnan(P[k]), np.nan, c); X[f"planted {k} {e}"] = np.rot90(c, int(r.integers(4)))[:, ::int(r.choice([1, -1]))]
P.update(X); names = [k for k in P if not k.startswith("planted")]
same = [{"FMI"}]; pairs = [(i, j) for i, j in itertools.combinations(names, 2) if i in NEW or j in NEW]; known = [("BRINE", K)]; pl = [(k, K) for k in X]; A = pairs + known + pl
real = score(P, A); print(len(pairs), "pairs,", len(known), "known,", len(pl), "planted; rounds", N0, flush=True); L = []
for e in range(N0): Q = {k: noise(v) for k, v in P.items()}; L.append(score(Q, A)); print("round", e, "best", round(float(L[-1].max()), 1), flush=True)
L = np.array(L); dead = L[:, :len(pairs)].std(0) < 1e-9; print('pairs that can never overlap enough, left out:', int(dead.sum()), [A[i] for i in np.flatnonzero(dead)][:12]); L[:, :len(pairs)][:, dead] += r.normal(0, 1e-3, (N0, int(dead.sum()))) if dead.any() else 0
z = (real - L.mean(0)) / L.std(0, ddof=1); zz = np.array([(L[e] - np.delete(L, e, 0).mean(0)) / np.delete(L, e, 0).std(0, ddof=1) for e in range(N0)]); n = len(pairs); zz[:, :n][:, dead] = -9; z[:n][dead] = -9; bar = zz[:, :n].max()
print(f"bar: highest standard score in the {N0} rounds over {n} pairs {bar:.2f}; best of each round: " + " ".join(f"{v:.1f}" for v in sorted(zz[:, :n].max(1))))
o = np.argsort(-z[:n]); print("pairs above the bar:", int((z[:n] > bar).sum()))
for i in o[:15]: print(f"   {A[i][0]} - {A[i][1]}: standard score {z[i]:.2f}, score {real[i]:.1f}, without shapes {L[:, i].mean():.1f} +- {L[:, i].std(ddof=1):.1f}")
print("by the old measure:"); [print(f"   {A[i][0]} - {A[i][1]}: score {real[i]:.1f}, standard score {z[i]:.2f}") for i in np.argsort(-real[:n])[:10]]
print("known:", *(f"{A[i]} score {real[i]:.1f}, standard score {z[i]:.2f}" for i in range(n, n + 1)))
for k in ("FMI", "REVI", "STRAND", "BRING"): v = [z[i] for i in range(n + 1, len(A)) if A[i][0].startswith("planted " + k)]; print(f"planted as {k}: {sum(q > bar for q in v)} of {len(v)} above the bar; standard scores", " ".join(f"{q:.1f}" for q in sorted(v)))
with open(OUT, "w") as f: w = csv.writer(f, delimiter="\t"); w.writerow("a b score mean_without_shapes spread standard_score".split()); [w.writerow([*A[i], *(f"{q:.3f}" for q in (real[i], L[:, i].mean(), L[:, i].std(ddof=1), z[i]))]) for i in range(len(A))]
