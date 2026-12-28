"""words.py WORK [real|own] : step 3. The 200 fixed public words at all places of the moving kind; 2,000 orders of the same letters at all places. Scale free 105 to 145, zero -6 to 6. Prints words of the list and scores only."""
import os, sys, pickle, warnings, numpy as np
warnings.simplefilter("ignore"); W, mode = sys.argv[1:3]; rng = np.random.default_rng(9); H = []
from choose import split
if mode == "own":
    for x in pickle.load(open(f"{W}/ours.pkl", "rb")):
        if x["kind"] == sys.argv[3]: H.append((x["o"]/np.quantile(x["o"], .99), 1, len(H)))
else:
    for n, s in enumerate(pickle.load(open(f"{W}/strands.pkl", "rb"))):
        M = s["M"]; k = np.isfinite(M).sum(0); m = np.nanmedian(M, 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); H.append((m[p::2], k[p::2], n))
        if len(sys.argv) > 3: H[-1] = (H[-1][0][::-1], H[-1][1][::-1] if np.ndim(H[-1][1]) else 1, n)      # control: read backwards
Y = np.concatenate([np.r_[h, np.full(60, np.nan)] for h, _, _ in H]); K = np.concatenate([np.r_[np.broadcast_to(k, len(h)), np.zeros(60)] for h, k, _ in H]); I = np.concatenate([np.full(len(h)+60, n) for h, _, n in H]); print(len(H), "sounds or strands,", int(np.isfinite(Y).sum()), "places")
def lay(P):
    "P: orders x length. Root of the middle square misfit at every place, in steps"
    L = P.shape[1]; V = np.lib.stride_tricks.sliding_window_view(Y, L); ok = np.isfinite(V).all(1); V = V[ok].astype("f4"); vm = V.mean(1); Q = V-vm[:, None]; vv = (Q*Q).sum(1); pm = P.mean(1); D = (P-pm[:, None]).astype("f4"); dd = (D*D).sum(1); return np.flatnonzero(ok), V, vm, Q, vv, pm, D, dd
def misfit(P, chunk=250):
    idx, V, vm, Q, vv, pm, D, dd = lay(P); L = P.shape[1]
    for a in range(0, len(P), chunk):
        F = Q@D[a:a+chunk].T; g = np.clip(F/(vv[:, None]+1e-9), 105, 145); b = np.clip(pm[a:a+chunk]-g*vm[:, None], -6, 6); r = pm[a:a+chunk]-g*vm[:, None]-b
        yield idx, np.sqrt(np.maximum((dd[a:a+chunk]-2*g*F+g*g*vv[:, None])/L+r*r, 0)), g
T = list(dict.fromkeys(x for l in open(__file__.rsplit("/", 1)[0]+"/"+os.environ.get("WORDS", "words.txt")) if l[0] != "#" for x in l.split())); R = []
for w in T:
    if len(w) < 5: continue
    c = np.array([list(w.encode())], "f4"); idx, m, g = next(misfit(c)); m = m[:, 0]; g = g[:, 0]; S = np.array([rng.permutation(c[0]) for _ in range(2000)]); S = S[(S != c).any(1)]; s = np.concatenate([e.min(0) for _, e, _ in misfit(S)]); j = int(m.argmin()); o = np.sort(m); lim = s.min(); hit = idx[m < lim]; far = m[np.abs(idx-idx[j]) > 3].min()
    R.append((w, m[j], far, s.min(), np.median(s), int((s <= m[j]).sum()), len(hit), len(set(I[hit])), int(K[idx[j]]), g[j]))
R.sort(key=lambda r: r[1]/r[3]); f = [r for r in R if r[5] == 0]; print(len(R), "words tried; below all 2,000 orders of their letters:", len(f), "| expected by luck about", round(len(R)/2000, 2))
print("word | misfit in steps | next best place | best and middle of the orders | places under the best order, in how many strands | readings averaged | scale")
for r in R[:45]: print(f"{r[0]:28s} {r[1]:5.1f} {r[2]:5.1f} | {r[3]:5.1f} {r[4]:5.1f} | orders as good {r[5]:4d} | places {r[6]:3d} in {r[7]:2d} | read {r[8]:2d} times | scale {r[9]:.0f}")
print("rank of the word among its orders, all words:", np.histogram([r[5] for r in R], [0, 1, 10, 100, 500, 1000, 1500, 2001])[0], "(bounds 0 1 10 100 500 1000 1500 2000)")
