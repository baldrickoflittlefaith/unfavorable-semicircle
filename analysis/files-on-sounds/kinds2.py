"""kinds2.py WORK : step 4: sounds of BELT and RATE that lie on contents of Unreal packages, and the file versions that fit best."""
import sys, pickle, struct, numpy as np
from collections import defaultdict, Counter
W = sys.argv[1]; I = [l.split("\t") for l in open(W+"/u.tsv")]; B = np.memmap(W+"/u.bin", "u1", "r"); S0 = np.array([int(r[0]) for r in I]); ver = np.array([struct.unpack("<i", bytes(B[s+12:s+16]))[0] for s in S0]); G = np.digitize(ver, [342, 435, 452, 483]); LAB = ["older", "to 4.7", "4.8", "4.9/4.10", "later"]; print("files in each group:", {LAB[k]: int(c) for k, c in sorted(Counter(G.tolist()).items())}, "bytes:", {LAB[k]: int(sum(int(r[1]) for r, g in zip(I, G) if g == k)) for k in range(5)})
ST = pickle.load(open(W+"/two/streams.pkl", "rb")); M = np.load(W+"/two/pieces.npz")["M"]; R = dict(np.load(W+"/two/r.npz")); T = defaultdict(list)
for j, m in enumerate(M): T[int(m[0])].append(j)
c = Counter(); hits = []; tot = Counter(); num = Counter()
for s, J in T.items():
    t = ST[s]["name"].split(" ")[0]; tot[t] += 1; k = sum(R["top"][j, 0] > .8 for j in J)
    if k >= len(J)/2: num[t] += 1; hits.append(s); c[" ".join(ST[s]["name"].split()[:2]) if t == "BELT" else t] += 1
print("sounds with half or more of their pieces over 0.8:", dict(num), "of", dict(tot), "|", dict(c)); r = M[:, 3] == 1; bk = Counter()
for s, J in T.items():
    q = [j for j in J if M[j, 3] == 1]
    if len(q) >= 2 and sum(R["top"][j, 1] > .8 for j in q) >= len(q)/2: bk["back"] += 1
    if len(q) >= 2 and sum(R["top"][j, 0] > .8 for j in q) >= len(q)/2: bk["the same pieces forward"] += 1
print("control, sounds with two or more pieces laid backwards, half of them over 0.8:", dict(bk))
f = np.searchsorted(S0, R["a"], "right")-1; Z = np.full((len(M), 5), .5); ok = R["d"] == 0; np.maximum.at(Z, (R["j"][ok], G[f[ok]]), R["v"][ok]); w = Counter(); n = 0
for s, J in sorted(T.items(), key=lambda t: ST[t[0]]["name"]):
    K = [j for j in J if R["top"][j, 0] > .8]
    if len(K) < 4: continue
    m = Z[K].mean(0); o = np.argsort(-m); n += 1; w[LAB[o[0]] if m[o[0]]-m[o[1]] >= .05 else "undecided"] += 1; print("  %-24s %2d of %2d pieces | " % (ST[s]["name"], len(K), len(J))+"  ".join("%s %.3f" % (LAB[g], m[g]) for g in range(5)))
print("best group by 0.05:", dict(w), "of", n)
