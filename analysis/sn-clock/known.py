"""known.py : the known list (hits.txt of analysis/belt-unreal) by the final marks; the clock must be 68 / row. And do clocks agree with speeds measured without them?"""
import re, pickle, sys
from records import *
nm = None; seen = set(); T = {}
for l in open(f"{P}/analysis/belt-unreal/hits.txt"):
    m = re.match(r"⊕BELT (\d+)", l)
    if m: nm = "BE"+m[1]; continue
    if not l.startswith("    ("): continue
    t = eval(l.strip()); a, b, row = t[6], t[7], t[8]; k = (nm, round(a, 1), round(row, 1))
    if k in seen: continue
    seen.add(k); y = np.array(load(nm)[int(a*SR):int(b*SR)], float); x = y[:, 0]-y[:, 1] if t[5] == "L-R" else y[:, "LR".index(t[5])]; r0 = 68000/row; r, s, q, *g, ok = judge2(x); r = r or 1.; fr = r/r0; good = min(abs(fr-u) for u in (1, .5))  < .001
    c = "over 21,000" if r0 > 21000 else "under 5,000" if r0 < 5000 else "judged"; T.setdefault(c, []).append((ok and good, ok and not good)); print(f"{nm} {t[5]} {a} s, {b-a:.2f} s long, clock by the rows {r0:.0f}, found {r:.0f}, swing {s:.3f} {q:.1f}, without lines {g[0]:.3f} {g[1]:.1f}", "RIGHT" if ok and good else "wrong rate" if ok else "none")
print({k: f"right {sum(a for a, _ in v)}, wrong rate {sum(b for _, b in v)}, of {len(v)}" for k, v in T.items()})
# speeds without clocks
V = pickle.load(open(f"{W}/BE/values.pkl", "rb")); like, rev = pickle.load(open(f"{W}/BE/pairs.pkl", "rb")); G = pickle.load(open(f"{W}/BE/groups.pkl", "rb")); keep = {i for g in G for i in g}; rng = np.random.default_rng(1); J = [(i, j) for i, j in zip(*np.nonzero(np.triu((like >= .9) & (rev < .7), 1))) if i in keep and j in keep and abs(np.log(V[i][4]/V[j][4])) > .02]; rng.shuffle(J); E = []; used = {}
for i, j in J:
    if used.get(i, 0) > 1 or used.get(j, 0) > 1: continue
    a, b = V[i], V[j]; v, w = a[5], b[5]; L = 200; best = (0,)
    for o in range(0, len(v)-L+1, 100):
        t = v[o:o+L]-v[o:o+L].mean(); c = np.correlate(w, t, "valid"); n = np.sqrt(np.maximum(np.convolve(w*w, np.ones(L), "valid"), .1*L*w.var())); u = int((c/n).argmax()); best = max(best, (float((c/n)[u]/np.linalg.norm(t)), o, u))
    if best[0] < .85: continue
    m, o, u = best; L = min(len(v)-o, len(w)-u, 1500)
    f = lambda q: np.array(load(q[0])[int((q[2]+.004)*SR):int((q[2]+q[3]-.004)*SR), "LR".index(q[1])], float)
    x, y = upsample(f(a)), upsample(f(b)); T_ = np.arange(o/a[4], (o+L)/a[4], 1/a[4]/2); t = at(x, T_); t -= t.mean(); sc = {}; q0 = a[4]/b[4]
    for q in np.exp(np.arange(-.03, .0301, .0005)):
        for sh in np.arange(-6, 7)*.25/b[4]: p = (T_-T_.mean())*q0*q+(u+L/2)/b[4]+sh; p = p[(p > 0)]; 
        if len(p) != len(T_): continue
        s = -1
        for sh in np.arange(-8, 9)*.25/b[4]: z = at(y, np.maximum((T_-T_.mean())*q0*q+(u+L/2)/b[4]+sh, 0)); z = z-z.mean(); s = max(s, float((z@t)/np.linalg.norm(z)/np.linalg.norm(t)+0))
        sc[float(q)] = s
    if not sc: continue
    q = max(sc, key=sc.get); E.append((q-1, L, sc[q], q0)); used[i] = used.get(i, 0)+1; used[j] = used.get(j, 0)+1
    if len(E) >= 40: break
E = np.array(E); print("speed by the waves alone against the ratio of the clocks:", len(E), "pairs, ratios", np.round(np.sort(E[:, 3]), 2).tolist()); print("difference in percent: middle %.3f, largest %.3f; over 400 values and more: largest %.3f; likeness, middle %.2f" % (100*np.median(abs(E[:, 0])), 100*abs(E[:, 0]).max(), 100*abs(E[E[:, 1] >= 400, 0]).max() if (E[:, 1] >= 400).any() else -1, np.median(E[:, 2])))
