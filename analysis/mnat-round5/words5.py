"""words5.py STRANDS.pkl PUB.pkl OUT.pkl : values of the index read as rows of whole words. Marks: CHECKS.txt, step 5"""
from entry_numbers import *; import math; rng = np.random.default_rng(8)
SPLIT = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+|[^A-Za-z\d]"); W1 = collections.defaultdict(set); NAMES = collections.defaultdict(set)
for i, p in enumerate(q):
    for x in entries(p[1]):
        t = x[5]
        if 2 < len(t) < 61 and max(t) < 127 and min(t) > 31 and not re.fullmatch(rb"[0-9A-F]{32}|\(.*|[\d., -]+", t) and not re.search(rb"[/\\:@]", t): NAMES[t.decode()].add(i)
for t, w in NAMES.items():
    for u in SPLIT.findall(t): W1[u] |= w
VOC = {u: len(w) for u, w in W1.items() if len(w) >= 2 or not u.isalpha()}; TOT = sum(VOC.values()); BYL = collections.defaultdict(list)
for u in VOC: BYL[len(u)].append(u)
BYL = {n: (v, np.array([list(u.encode()) for u in v], float), np.array([math.log(VOC[u] / TOT) for u in v])) for n, v in BYL.items() if n <= 20}
def decode(y, sg, B=30, skip=None):
    n = len(y); T = [[] for _ in range(n + 1)]; T[0] = [(0., ())]
    for i in range(n):
        if not T[i]: continue
        T[i] = sorted(T[i], key=lambda t: -t[0])[:B]
        for L, (v, C, p) in BYL.items():
            if i + L > n: continue
            e = -.5 * np.minimum(((C - y[i:i + L]) / sg) ** 2, 12.25).sum(1) + p; k = np.argsort(-e)[:12]
            for j in k:
                if skip and v[j] in skip: continue
                T[i + L] += [(s + e[j], w + (v[j],)) for s, w in T[i][:B]]
    r = sorted(T[n], key=lambda t: -t[0]); seen = []; 
    for s, w in r:
        if "".join(w) not in [x[1] for x in seen]: seen.append((s, "".join(w)))
        if len(seen) == 3: break
    if not seen: return "", 0, -1e9, 99.
    w = seen[0][1]; return w, seen[0][0] - (seen[1][0] if len(seen) > 1 else -1e9), seen[0][0], float(np.sqrt(np.mean((y - np.array(list(w.encode()))) ** 2)))
def verdict(y, sg, orders=200, skip=None):
    w, m, s, e = decode(y, sg, skip=skip)
    if m < 2 or e > 1.4 * sg: return w, m, e, ""
    return w, m, e, ("READ" if m >= 5 else "LIKELY") if all(decode(rng.permutation(y), sg, 4)[2] < s for _ in range(orders)) else ""
if __name__ == "__main__":
    good = [n for n in range(len(O)) if LO[n][0] < 7]; ER = {n: [e for e in LO[n][1] if np.isfinite(e).all()] for n in good}; cand = [t for t, w in NAMES.items() if 8 <= len(t) <= 30 and len(w) == 1 and re.search(r"[A-Za-z]{3}", t)]; P = collections.Counter()
    for t in rng.permutation(cand)[:400]:
        n = int(rng.choice(good)); e = np.concatenate([ER[n][j] for j in rng.permutation(len(ER[n]))[:6]]); e = e[:len(t)]
        if len(e) < len(t): continue
        i = next(iter(NAMES[t])); sk = {u for u in SPLIT.findall(t) if W1[u] <= {i}}; v = verdict(np.array(list(t.encode())) + e, LO[n][0] * 1.1, 20, sk); k = "clean " if LO[n][0] < 4 else "rough "; P[k + "planted"] += 1; P[k + v[3]] += 1; P[k + v[3] + " right"] += v[0] == t
    print("PLANTED", dict(P), flush=True); tot = collections.Counter(); out = []
    for n in good:
        o, w, f = O[n], WT[n], FR[n]; sg = LO[n][0] * 1.1; c = "clean " if LO[n][0] < 4 else "rough "
        for i, (a, z, k) in enumerate(f):
            if k or not 3 <= z - a <= 40 or z - a == 32 or a < 25: continue
            y = read(o, w, a, z - a); h = read(o, w, a - 21, 20)
            if not np.isfinite(y).all() or not np.isfinite(h).all() or abs(h[17] - 1 - (z - a)) > 6: continue
            lab = next((f[j][2][0].decode() for j in range(i - 1, max(-1, i - 4), -1) if f[j][2] and f[j][2][0] != MAN), ""); v = verdict(y, sg); b = verdict(y[::-1], sg, 20); s = verdict(rng.permutation(y), sg, 20)
            for q_, g in (("", v), ("backwards ", b), ("shuffled ", s)): tot[c + q_ + (g[3] or "none")] += 1
            out.append((n, a, z - a, lab, h[0], h[1], v, len(NAMES.get(v[0], ())), sorted(NAMES.get(v[0], ()))[:60]))
        print(n, dict(tot), flush=True)
    pickle.dump(out, open(sys.argv[3], "wb"))
