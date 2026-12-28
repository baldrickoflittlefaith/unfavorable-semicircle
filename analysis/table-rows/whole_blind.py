"""whole_blind.py RESULT.jsonl: is there one clock at which most row lengths of a soundtrack are whole numbers? No clock is given."""
import sys, json, numpy as np, judge
C = np.exp(np.arange(np.log(1000), np.log(48000), 1e-4))
for l in open(sys.argv[1]):
    d = json.loads(l); r = judge.runs(d["R"]); K = {(round(np.log(g["T"])/.002), int(g["a"])): g["T"] for g in r if g["T"] < 60}; T = np.array(sorted(K.values()))/1000
    if len(T) < 20: continue
    if len(T) > 400: T = np.random.default_rng(1).choice(T, 400, replace=False)
    best = (0, 0, 0); q = []
    for c in np.array_split(C, 40):
        w = T[:, None]*c; ok = (w >= 3) & (w <= 60); g = (abs(w-np.round(w)) < .02) & ok; s = g.sum(0)/np.maximum(ok.sum(0), 1)*(ok.mean(0) > .5); q += list(s)
    q = np.array(q); k = q.argmax(); w = T*C[k]; n = np.round(w).astype(int)[(abs(w-np.round(w)) < .02) & (w >= 3) & (w <= 60)]; u = sorted(set(n)); base = [a for a in u if not any(a != b and a % b == 0 for b in u)]
    print(f"{d['f'].split('/')[-1][:34]:36s}{len(T):4d} rows; best clock {C[k]:9.2f}: {q[k]:.2f} whole (median of all clocks {np.median(q[q > 0]) if (q > 0).any() else 0:.2f});", "lengths", " ".join(f"{a}({(n == a).sum()})" for a in sorted(u, key=lambda a: -(n == a).sum())[:9]), "| PASS" if q[k] >= .5 and len(base) >= 3 else "")
