"""why22.py WORK : why do most strings of 22 letters miss the name by over 6 steps? Numbers only."""
import re, sys
src = open(__file__.replace("why22", "manager")).read().split('for w in [NM')[0]; exec(src)
H = [x for x in ST if len(x[3]) == 22]; m = np.array([mis(x[3], NM) for x in H]); print("misfit histogram, bins of 2 steps:", np.histogram(m, np.arange(0, 41, 2))[0]); c = np.array(list(NM.encode()), float)
r = np.array([np.corrcoef(x[3], c)[0, 1] for x in H]); print("likeness to the name: quantiles", np.round(np.quantile(r, [.05, .25, .5, .75, .95]), 2), "| over 0.8:", int((r > .8).sum()), "of", len(r)); P = [rng.permutation(c) for _ in range(2000)]; Q = np.array([(x[3]-x[3].mean())/x[3].std() for x in H]); s = np.array([((Q@((p-p.mean())/p.std())/22) > .8).sum() for p in P]); print("   orders of the letters: most strings over 0.8:", s.max())
b = m > 10; print("strings over 10 steps:", int(b.sum()), "in strands", len({x[0] for x, k in zip(H, b) if k})); B = np.array([x[3] for x, k in zip(H, b) if k]); Z = (B-B.mean(1, keepdims=True))/B.std(1, keepdims=True); C = Z@Z.T/22; print("likeness among these: middle", round(float(np.median(C)), 2)); z = np.median(Z, 0); print("   their common shape against the name:", round(float(np.corrcoef(z, c)[0, 1]), 2), "| moved by one letter:", round(float(np.corrcoef(z[1:], c[:-1])[0, 1]), 2), round(float(np.corrcoef(z[:-1], c[1:])[0, 1]), 2), "| read backwards:", round(float(np.corrcoef(z[::-1], c)[0, 1]), 2))
v = np.array([mis(x[3], NM) for x in H if x[1] == 1]); print("single playings under 6:", int((v < 6).sum()), "of", len(v)); rate = {}
A_, G_, _ = pickle.load(open(f"{W}/groups.pkl", "rb")); S_ = pickle.load(open(f"{W}/strands.pkl", "rb"))
for x, e in zip(H, m): rate.setdefault("BELT" if A_[S_[x[0]]["mem"][0]]["set"] == "BE" else "RATE", []).append(e)
print({k: (len(v), "under 6:", int((np.array(v) < 6).sum()), "middle %.1f" % np.median(v)) for k, v in rate.items()})
