"""known.py : P1 (sound of ⊕BROTHER 32 in ⊕BELT), P2 (planted), P3 (⊕RATE over ⊕BROTHER 16)."""
from ov import *
K = pickle.load(open(f"{W}/refs.pkl", "rb")); X = [k["x"] for k in K]; name = lambda i: f"{K[i]['k']}{K[i]['c']} {K[i]['a']:.2f}"
def run(names, ids, back=False, cut=.42, lo=1/8, hi=4):
    T1 = Tracks(names, 1200, 2); R = Refs([X[i] for i in ids], back); h, tot = scan(T1, R, lo, hi, cut); h = merge(h); T2 = Tracks(names, 2300, 1); f = fine(T2, R, h) if len(h) else np.zeros((0, 4)); return h, f, tot
if __name__ == "__main__":
    print("P1. The sound shared by ⊕BROTHER 32 and ⊕BELT"); ids = [i for i, k in enumerate(K) if k["src"] == "known32"]
    for back in (False, True):
        h, f, tot = run(["BR32L", "BR32R"], ids, back, .36); o = np.argsort(-f[:, 0])[:12]; print(" backwards" if back else " forwards", len(h), "hits; pieces with enough detail", tot.sum(0))
        for a in o: print(f"   {name(ids[int(h[a, 0])])} at speed {f[a, 1]:.4f} in BR32{'LR'[int(h[a, 4])]} {f[a, 2]:.3f} s: stage 1 {h[a, 6]:.2f}, stage 2 {f[a, 0]:.2f}, 1.5% off {f[a, 3]:.2f}")
    print("P3. ⊕RATE over ⊕BROTHER 16, 200 references drawn with seed 3"); rng = np.random.default_rng(3); ids = [i for i, k in enumerate(K) if k["k"] == "RATE"]; ids = sorted(rng.choice(ids, min(200, len(ids)), replace=False))
    for back in (False, True):
        h, f, tot = run(["BR16L"], ids, back, .36); ok = abs(np.log(f[:, 1]/1.132)) < .003; print(" backwards" if back else " forwards", len(ids), "references; highest stage 2 %.2f;" % f[:, 0].max(), "references with a hit at 1.132 +-0.3%:", *[f"over {c}: {len(set(h[ok&(f[:, 0] >= c), 0]))}" for c in (.36, .5, .6, .7)], "| at any speed:", *[f"over {c}: {len(set(h[f[:, 0] >= c, 0]))}" for c in (.36, .5, .6, .7)])
    print("P2. Planted"); plan = pickle.load(open(f"{W}/plan.pkl", "rb")); ids = [p["ref"] for p in plan]; T = [0, 1, 12, 13, 15, 18, 19, 32, 45, 48]; res = {}
    for lv in (6, 0, -6, -12):
        h, f, tot = run([f"PL{lv}_{n}" for n in T], ids, False, .36); got = np.zeros((160, 2))
        for a in range(len(h)):
            p = plan[int(h[a, 0])]
            if h[a, 4] == p["track"] and abs(np.log(h[a, 2]/p["s"])) < .015 and -.1 < h[a, 5]-p["t"] < .15 and f[a, 0] > got[int(h[a, 0]), 1]: got[int(h[a, 0])] = h[a, 6], f[a, 0]
        res[lv] = got; use = tot[:, 1] > 0; s = np.array([p["s"] for p in plan]); print(f" {lv:+d} dB: found over 0.5 {np.mean(got[:, 1] >= .5):.0%}, over 0.45 {np.mean(got[:, 1] >= .45):.0%}, over 0.4 {np.mean(got[:, 1] >= .4):.0%} of 160; by speed (over 0.5) 1/8-1/4 1/4-1/2 1/2-1 1-2 2-4:", *["%.0f%%" % (100*np.mean(got[(s >= a)&(s < 2*a), 1] >= .5)) for a in (.125, .25, .5, 1, 2)], "| middle score", np.median(got[:, 1]).round(2), flush=True)
    pickle.dump(res, open(f"{W}/planted.pkl", "wb"))
