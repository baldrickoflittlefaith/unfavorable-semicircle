"""power.py GROUPS.pkl STRANDS.pkl POINTS.tsv PUB.pkl CN.pkl : step 7. How much of an index BELT/RATE hold; planted cases. Numbers only."""
import sys, pickle, struct, re, warnings, numpy as np
from overlay import lay, streams, sounds
from compare_numbers import frames
from pieces import PC, sg, wrap
warnings.simplefilter("ignore"); L = sounds(*sys.argv[1:3]); P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[3]) if l[0].isdigit()]); S = streams(P); D = pickle.load(open(sys.argv[4], "rb")); G = pickle.load(open(sys.argv[5], "rb"))[1]; rng = np.random.default_rng(7); K = b"FindInBlueprintManager\0"
nm = [k for k in L if len(L[k][1]) >= 150]; idx = {k: i for i, k in enumerate(nm)}; pos = {k: (k, 0) for k in nm}; mem = {k: [k] for k in nm}; E = []
for i, a in enumerate(nm):
    for b in nm[i+1:]:
        d, N, r = lay(L[a][1], L[b][1]); j = np.argmax(np.where(r >= .85, r*np.sqrt(N), 0)); 
        if r[j] < .85: continue
        x, y = G[a], G[b]; e = [wrap(p[1]-q[1]) for p in x for q in y if q[0]-p[0] == d[j]]; h = [p[2]-q[2] for p in x for q in y if q[0]-p[0] == d[j]]
        if (len(e) and abs(np.median(e)) < 6 and abs(np.median(h)) < max(3, 2*np.std(h)/np.sqrt(len(h)))) or (not e and r[j] >= .9): E.append((float(r[j]*np.sqrt(N[j])), a, b, int(d[j])))
for _, a, b, d in sorted(E, reverse=True):
    (ra, pa), (rb, pb) = pos[a], pos[b]
    if ra == rb: continue
    s = pa-d-pb
    for k in mem[rb]: pos[k] = (ra, pos[k][1]+s)
    mem[ra] += mem.pop(rb)
def union(names, frame=True):
    t = 0
    for m in mem.values():
        m = [k for k in m if k in names]
        if not m: continue
        iv = sorted((pos[k][1], pos[k][1]+len(L[k][1])) for k in m); e = -10**9
        for a, b in iv: t += max(0, b-max(a, e)); e = max(e, b)
    return t
fr = {k for k in nm if len(G[k]) >= 2}; M = union(fr); print("7a. sounds and strands with an index frame: %d, in %d groups; bytes in all sounds %d, each place once: M = %d" % (len(fr), sum(any(k in fr for k in m) for m in mem.values()), sum(len(L[k][1]) for k in fr if k[0] == "A"), M))
Hb = []
for k in nm:
    r = G[k]
    if len(r) < 10: continue
    se = lambda c: np.std(r[:, c])/np.sqrt(len(r)); z = (r[:, 3].mean()+r[:, 4].mean())/2
    if abs(r[:, 3].mean()) < 2 and abs(r[:, 4].mean()) < 2 and se(2) < 1: Hb.append((r[:, 2].mean(), se(2), k, r[:, 1]))
g = {}
for x in Hb: g.setdefault(pos[x[2]][0], []).append(x)
hs = sorted(np.mean([x[0] for x in v]) for v in g.values()); print("7b. groups whose high byte is read (error under 1):", len(hs), "| high bytes", np.round(hs, 1))
B = []
for d in D:
    n = struct.unpack("<ii", d[1][:8]) if len(d[1]) > 8 else (0, 0)
    if 100 < n[1] < 50000 and 20 < n[0]/n[1] < 200: B.append(n[0]/n[1])
top = max(hs) if hs else np.nan; size = (top+1)*256*np.median(B); print("   bytes an entry in public indexes %.0f; index if one file: at least %.0f entries, %.0f bytes; coverage c = %.2f" % (np.median(B), top*256, size, M/size)); n = [struct.unpack("<ii", d[1][:8])[1] for d in D if len(d[1]) > 8]; print("   public indexes with %.0f entries or more: %d of %d" % (top*256, sum(top*256 <= v < 1e6 for v in n), len(n)))
q = frames(S["E"], .9)[0]; e3 = q[(q[:, 0] >= 1697) & (q[:, 0] <= 2640)]; lo = np.median(wrap(e3[:, 1]-120))+120; held = []
for h in range(int(round(top))+1): held.append(any(abs(np.mean([y[0] for y in v])-h) < .75 and any(((x[3] % 256) > lo-10).any() and ((x[3] % 256) < lo+10).any() for x in v) for v in g.values()))
print("7c. HOLDOUT's E3 stands at number %.0f modulo 256; high bytes 0 to %d for which strands with a read high byte hold it: %d of %d" % (lo, len(held)-1, sum(held), len(held)))
print("7d. planted"); big = [i for i, d in enumerate(D) if len(d[1]) > 6000]; ER = dict(E1=13, E3=10, E4=10, O1=16, O3=20)
def nums(s, a, b): return {m.start()-13-a: s[m.start()-13] for m in re.finditer(K, s) if a <= m.start()-13 < b-40}
def played(u, sd): v = u+rng.normal(0, sd, len(u)); w = u.copy(); w[1:] += .08*u[:-1]; return w+v-u
for p, st, a, b in PC:
    n = b-a; gap = np.isfinite(S[st][a:b]); res = {"same": [0, 0, 0], "other": [0, 0, 0]}
    for t in range(300):
        i, j = rng.choice(big, 2, replace=False); s = D[i][1]; o0 = rng.integers(0, len(s)-n); u = sg(np.frombuffer(s, "u1").astype(int)); h = np.where(gap, u[o0:o0+n]+rng.normal(0, ER[p], n), np.nan); hn = nums(s, o0, o0+n)
        for w in ("same", "other"):
            if w == "same": ov = rng.integers(150, n+1); ln = rng.integers(ov, 4000); st0 = max(0, o0+ov-ln) if rng.random() < .5 else o0+n-ov; T, sn = s, st0; v = u
            else: T = D[j][1]; ln = 4000; sn = rng.integers(0, len(T)-2000); v = sg(np.frombuffer(T, "u1").astype(int))
            x = played(v[sn:sn+ln], 5)
            if len(x) < 150: continue
            d, N, r = lay(h, x); k = np.argmax(np.where(r >= .85, r*np.sqrt(N), 0)); res[w][0] += 1
            if r[k] < .85: continue
            res[w][1] += 1; xn = nums(T, sn, sn+ln); e = [wrap(float(hn[q])-xn[q+d[k]]) for q in hn if q+d[k] in xn]
            res[w][2] += bool(e) and abs(np.median(np.array(e)+rng.normal(0, ER[p], len(e)))) < 3*ER[p]/np.sqrt(len(e))
    print("   %s: same index: found at 0.85 in %d of %d, numbers agree too in %d | other index: %d of %d, numbers agree too in %d" % (p, res["same"][1], res["same"][0], res["same"][2], res["other"][1], res["other"][0], res["other"][2]))
