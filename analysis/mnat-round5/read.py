"""read.py STRANDS.pkl PUB.pkl OUT.pkl : every value of the index by letters, with controls. Marks: CHECKS.txt, step 2. Prints counts; the readings go to OUT.pkl in the scratch folder"""
from letters import *
import math; rng = np.random.default_rng(5); fam = (380, 444, 915, 1364, 1369)
TX = collections.defaultdict(set)
for i, p in enumerate(q):
    for x in entries(p[1]):
        if x[5] and max(x[5]) < 127 and min(x[5]) > 31: TX[x[5]].add(i)
class LM:
    def __init__(s, T, N=5):
        s.N = N; s.c = [collections.defaultdict(collections.Counter) for _ in range(N + 1)]
        for t, w in T.items():
            u = b"\1" * N + t + b"\2"; g = 1 + math.log(len(w))
            for j in range(N, len(u)):
                for k in range(N + 1): s.c[k][u[j - k:j]][u[j]] += g
        s.m = {}
    def p(s, h):
        """log share of each of 256 signs after h"""
        if h in s.m: return s.m[h]
        v = np.full(256, 1e-9); v[32:127] = 1 / 96; v[2] = 1 / 96
        for k in range(s.N + 1):
            c = s.c[k].get(h[len(h) - k:])
            if c is None: break
            n = sum(c.values()); d = len(c); w = np.zeros(256); w[list(c)] = list(c.values()); v = (w + 1.5 * d * v) / (n + 1.5 * d)
        s.m[h] = np.log(v); return s.m[h]
CH = np.arange(32, 127)
def decode(y, lm, sg, B=60):
    beam = [(0., b"\1" * lm.N)]; E = -.5 * np.minimum(((y[:, None] - CH) / sg) ** 2, 12)
    for j in range(len(y)):
        nx = []
        for s, h in beam:
            t = s + E[j] + lm.p(h[-lm.N:])[32:127]; nx += [(float(t[k]), h + bytes([32 + k])) for k in np.argpartition(-t, 12)[:12]]
        nx.sort(key=lambda x: -x[0]); beam = nx[:B]
    r = sorted(((s + lm.p(h[-lm.N:])[2], h[lm.N:]) for s, h in beam), key=lambda x: -x[0]); w = r[0][1]; return w, r[0][0] - r[1][0], r[0][0], float(np.sqrt(np.mean((y - np.array(list(w))) ** 2)))
def verdict(y, lm, sg, orders=100):
    w, m, s, e = decode(y, lm, sg)
    if e > 1.5 * sg or m < 2: return w, m, s, e, ""
    o = max(decode(rng.permutation(y), lm, sg, 8)[2] for _ in range(orders)); return w, m, s, e, ("READ" if m >= 5 else "LIKELY") if s > o else ""
if __name__ == "__main__":
    SG = {}
    for n, (o, f, w) in enumerate(zip(O, FR, WT)):
        SG[n] = LO[n][0] * 1.1
    lm = LM(TX); known = [w for w in TEST]; lm2 = LM({t: w for t, w in TX.items() if t not in TEST}); out = []; tot = collections.Counter()
    for n, (o, f, w) in enumerate(zip(O, FR, WT)):
        if SG[n] > 8: tot["strands too poor"] += 1; continue
        for i, (a, z, k) in enumerate(f):
            if k or not 3 <= z - a <= 70 or a < 25: continue
            y = read(o, w, a, z - a)
            if not np.isfinite(y).all(): continue
            lab = next(((f[j][2][0].decode(), a - f[j][1]) for j in range(i - 1, max(-1, i - 4), -1) if f[j][2]), ("", 0)); num = read(o, w, a - 21, 2); ln = float(read(o, w, a - 4, 1)[0])
            if abs(ln - 1 - (z - a)) > 6: continue
            v = verdict(y, lm, SG[n]); b = verdict(y[::-1], lm, SG[n], 30); s = verdict(rng.permutation(y), lm, SG[n], 30); tot["strings"] += 1; tot[v[4]] += 1; tot["backwards " + b[4]] += 1; tot["shuffled " + s[4]] += 1; t = named(y, TEST, 12); c = None
            if t:
                c = decode(y, lm2, SG[n]); tot["known"] += 1
                if v[4] == "READ": tot["known READ"] += 1; tot["known READ right"] += v[0] == t[0]
                if c[1] >= 5: tot["left out READ"] += 1; tot["left out READ right"] += c[0] == t[0]
            out.append((n, a, z - a, lab, num, ln, v, sorted(TX.get(v[0], ()))[:50], len(TX.get(v[0], ()))))
        print(n, "sigma %.1f" % SG[n], dict(tot), flush=True)
    pickle.dump((SG, out), open(sys.argv[3], "wb")); print(dict(tot))
