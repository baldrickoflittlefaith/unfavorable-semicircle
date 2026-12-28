"""names6.py STRANDS.pkl PUB.pkl : public names once more with the new filter, repeats, and the shift of the numbers. Marks: CHECKS.txt, step 6"""
from words5 import *; fam = {380, 444, 915, 1364, 1369}; BN = collections.defaultdict(list)
for t in NAMES: BN[len(t)].append(t)
AR = {n: np.array([list(t.encode()) for t in v], float) for n, v in BN.items()}; SH = {n: rng.permuted(a, axis=1) for n, a in AR.items()}
def err(y, C): d = y - C; b = np.clip(d.mean(1), -4, 4); return np.sqrt(((d - b[:, None]) ** 2).mean(1))
def name(y, A, sg, orders=True):
    C = A.get(len(y))
    if C is None: return None
    e = err(y, C); o = np.argsort(e)[:40]; k = o[0]
    if e[k] > min(7, 1.4 * sg): return None
    nx = next((e[j] for j in o[1:] if (C[j] != C[k]).sum() >= 2), 99.)
    if nx < 1.4 * e[k] or (orders and err(y, np.array([rng.permutation(C[k]) for _ in range(200)])).min() <= e[k]): return None
    return bytes(C[k].astype("u1")).decode(), float(e[k]), float(nx)
V = []; hit = []; tot = collections.Counter()
for n in range(len(O)):
    if LO[n][0] > 9: continue
    for a, z, k in FR[n]:
        if k or not 5 <= z - a <= 45 or a < 25: continue
        y = read(O[n], WT[n], a, z - a); L = read(O[n], WT[n], a - 4, 1)[0]
        if not np.isfinite(y).all() or not abs(L - 1 - (z - a)) < 9: continue
        V.append((n, a, y))
        if z - a < 8: continue
        tot["strings"] += 1; r = name(y, AR, LO[n][0]); tot["named"] += r is not None; tot["backwards"] += name(y[::-1], AR, LO[n][0]) is not None; tot["shuffled names"] += name(y, SH, LO[n][0]) is not None
        if r: hit.append((n, a, *r))
if __name__ == "__main__":
    print(dict(tot)); g = collections.defaultdict(list); [g[h[2]].append(h) for h in hit]
    for t, v in sorted(g.items(), key=lambda x: (bool(NAMES[x[0]] & fam), -len(x[1]))): print("%-42s template family: %-3s public indexes %4d | readings %d, best error %.1f next %.1f | strand and place %s" % (t, "yes" if NAMES[t] & fam else "NO", len(NAMES[t]), len(v), min(x[3] for x in v), min(v, key=lambda x: x[3])[4], [(x[0], x[1]) for x in v][:5]))
    U = [(n, a, y) for n, a, y in V if not any(h[0] == n and h[1] == a for h in hit) and LO[n][0] < 7]; pairs = back = 0; adj = collections.defaultdict(set)
    for i, (n, a, y) in enumerate(U):
        for j in range(i):
            m, b, x = U[j]
            if len(x) != len(y) or len(y) in (22, 32, 45) or (m, b) == (n, a): continue
            s = 1.6 / 1.6 * np.hypot(LO[n][0], LO[m][0]) * .9; f = lambda u, v: np.sqrt(np.mean((u - v - np.clip((u - v).mean(), -4, 4)) ** 2))
            if f(x, y) < s and y.std() > 1.5 * s: pairs += 1; adj[i].add(j); adj[j].add(i)
            if f(x[::-1], y) < s and y.std() > 1.5 * s: back += 1
    print("REPEATS: pairs of unknown strings that agree", pairs, "| one of them turned round", back)
    done = set()
    for i in sorted(adj, key=lambda i: -len(adj[i])):
        if i in done: continue
        c = [i] + [j for j in adj[i] if j not in done]; done |= set(c); w = np.array([1 / LO[U[j][0]][0] ** 2 for j in c]); y = sum(wj * (U[j][2] - np.clip((U[j][2] - U[i][2]).mean(), -4, 4)) for wj, j in zip(w, c)) / w.sum(); sg = max(2.2, w.sum() ** -.5 * 1.3); v = verdict(y, sg); r = name(y, AR, 1.2 * sg)
        print("  length %d, %d readings at %s: public name %s; words: %s" % (len(y), len(c), [(U[j][0], U[j][1]) for j in c][:6], r[0] if r else "none", "%s (%s, margin %.1f, error %.1f)" % (v[0], v[3], v[1], v[2]) if v[3] else "open"))
