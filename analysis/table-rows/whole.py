"""whole.py RESULT.jsonl NAME_PART CLOCK: are the row lengths of a soundtrack whole numbers of its clock, more often than at some 400 other clocks (0.1% away or more)?"""
import sys, json, numpy as np, judge
c = float(sys.argv[3])
for l in open(sys.argv[1]):
    d = json.loads(l)
    if sys.argv[2] not in d["f"]: continue
    r = judge.runs(d["R"]); K = {(round(g["T"]*c/1000, 1), int(g["a"])): g["T"] for g in r if 3 <= g["T"]*c/1000 <= 100}; T = np.array(sorted(K.values()))/1000
    if len(T) < 5: print(d["f"].split("/")[-1][:30], "only", len(T), "runs"); continue
    s = lambda k: float((abs(T*k-np.round(T*k)) < .02).mean()); o = np.array([s(c*k) for k in np.linspace(.9, 1.1, 400) if abs(k-1) > .001]); w = T*c; n = np.round(w).astype(int)[abs(w-np.round(w)) < .02]
    print(d["f"].split("/")[-1][:30], f"{len(T)} rows and places, clock {c}: whole {s(c):.3f}; other clocks: median {np.median(o):.3f}, highest {o.max():.3f}; lengths (count):", " ".join(f"{a}({b})" for a, b in sorted({k: int((n == k).sum()) for k in set(n)}.items(), key=lambda q: -q[1])[:16]))
