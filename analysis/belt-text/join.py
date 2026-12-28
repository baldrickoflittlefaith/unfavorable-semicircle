"""join.py WORK : lays playings of one recording over each other. A link counts only if the WHOLE overlap (200 values or more) agrees at 0.9 in moving values; contradictory places are counted. Averages, and the error of a value from pairs (step 2). Numbers only."""
import warnings, sys, pickle, collections, numpy as np
warnings.simplefilter('ignore'); W = sys.argv[1]; A, G, link = pickle.load(open(f"{W}/groups.pkl", "rb")); D = {}
def full(i, j, lag):
    "value t of i = value t+lag of j"
    a, b = A[i], A[j]; lo = max(0, -lag); hi = min(len(a["v"]), len(b["v"])-lag); return lo, hi
def moving(x, lo, hi):
    "heights on the grid of all values: moving kind only"
    p = 1-x["p"]; t = np.arange(len(x["o"]))*2+p; k = (t >= lo) & (t < hi); return t[k], x["o"][k]
E2 = []; ok = no = par = 0; seen = set(); good = []
for i, j, lag, r in link:
    if (i, j, lag) in seen: continue
    seen.add((i, j, lag)); lo, hi = full(i, j, lag)
    if (A[i]["p"]+lag-A[j]["p"]) % 2: par += 1; continue
    ta, a = moving(A[i], lo, hi); tb, b = moving(A[j], lo+lag, hi+lag); m = min(len(a), len(b)); a, b = a[:m], b[:m]
    if m < 100: continue
    c = np.corrcoef(a, b)[0, 1]
    if c < .9: no += 1; continue
    ok += 1; g = (a@b)/(b@b); d = a-g*b; g = np.sqrt((a@a)/(b@b)); good.append((i, j, lag, c, g, m))
    if i < j: E2.append((1.4826*np.median(np.abs(a-g*b))/np.sqrt(2)/np.quantile(a, .99), (a-g*b).std()/np.sqrt(2)/np.quantile(a, .99), abs(np.log(A[i]["rate"]/A[j]["rate"])) > .01, m))
print("links whole overlap agrees:", ok, "| not:", no, "| parity differs:", par)
e = np.array(E2); 
for s in (0, 1): k = e[:, 2] == s; print("other clock" if s else "same clock", k.sum(), "pairs; error of one moving value over the 99%% height: middle difference %.3f (quarters %.3f %.3f), spread %.3f" % (*np.quantile(e[k, 0], [.5, .25, .75]), np.median(e[k, 1])) if k.any() else "")
pos = {i: (i, 0) for i in range(len(A))}; mem = {i: [i] for i in pos}; bad = agree = 0    # strand, place of value 0
for i, j, lag, c, g, m in sorted([q for q in good if q[3] >= .93 and q[5] >= 400], key=lambda q: -q[5]*(q[3]-.9)):
    (a, x), (b, y) = pos[i], pos[j]
    if a == b: agree += y == x-lag; bad += y != x-lag; continue
    d = x-lag-y
    for k in mem[b]: pos[k] = (a, pos[k][1]+d)
    mem[a] += mem.pop(b)
pos = {k: v[1] for k, v in pos.items()}; cl = list(mem.values()); print("strands", len(cl), "| further links that agree", agree, "refused", bad)
out = []
for mem in sorted(cl, key=len, reverse=True):
    o0 = min(pos[i] for i in mem); n = max(pos[i]+len(A[i]["v"]) for i in mem)-o0; S = [np.full(n, np.nan) for _ in mem]
    for s, i in zip(S, mem):
        x = A[i]; q = np.quantile(x["o"], .99); w = 1/q; a = pos[i]-o0; s[a+1-x["p"]:a+1-x["p"]+2*len(x["o"]):2] = x["o"]*w; s[a+x["p"]:a+x["p"]+2*len(x["c"]):2] = x["c"]*w
    M = np.array(S)
    if len(mem) > 2:                                                         # each playing against the middle of the others
        keep = []
        for r in range(len(mem)):
            z = np.nanmedian(np.delete(M, r, 0), 0); k = np.isfinite(z) & np.isfinite(M[r]); keep.append(k.sum() < 200 or np.corrcoef(z[k], M[r][k])[0, 1] >= .9)
        print("  leave out", len(mem)-sum(keep), "of", len(mem)); M = M[keep]; mem = [i for i, k in zip(mem, keep) if k]
    out.append(dict(mem=mem, M=M.astype("f4"))); print(len(mem), "playings,", n, "values; clocks", len({round(A[i]["rate"]) for i in mem}), ";", ",".join(sorted({A[i]["track"] for i in mem})), "; read at least 3 times:", int((np.isfinite(M).sum(0) >= 3).sum()))
pickle.dump(out, open(f"{W}/strands.pkl", "wb"))
