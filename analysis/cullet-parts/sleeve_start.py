"""Which ten-face boxes list floor and walls as the sleeve does? python -B sleeve_start.py WORK/x.json ..."""
import sys, json, itertools; from collections import Counter
WANT = (0, 11, 2, 1, 10, 9, 5, 6, 7, 8, 4, 3)      # columns of the sleeve's faces 4 to 9 and 14 to 19
def nb(F): 
    E = {}
    for i, f in enumerate(F):
        for k in range(len(f)): E.setdefault(frozenset((f[k], f[(k + 1) % len(f)])), []).append(i)
    return E
def test(F):
    """floor pairs that fit"""
    if len(F) not in (8, 10) or any(len(f) != 4 for f in F): return []
    E = nb(F); out = []
    for e, x in E.items():
        if len(x) != 2: continue
        a, b = sorted(x); sq = []
        # walls round the floor: faces on the six outer edges of a + b, in ring order
        ed = [(f[k], f[(k + 1) % 4], i) for i in (a, b) for f in (F[i],) for k in range(4) if frozenset((f[k], f[(k + 1) % 4])) != e]; adj = {}
        for u, v, i in ed: adj.setdefault(u, []).append((v, i)); adj.setdefault(v, []).append((u, i))
        if len(adj) != 6: continue
        s = min(adj); ring = []; p = None; u = s
        for _ in range(6):
            v = [t for t, i in adj[u] if t != p or len(adj[u]) == 1]
            v = v[0]; w = [i for i in E[frozenset((u, v))] if i not in (a, b)]; ring.append(w[0] if w else None); p, u = u, v
        if None in ring or len(set(ring)) != 6: continue
        # walls must join each other round the ring and leave exactly the other long side
        if not all(any(len(x) == 2 and set(x) == {ring[k], ring[(k + 1) % 6]} for x in E.values()) for k in range(6)): continue
        rest = [i for i in range(len(F)) if i not in ring and i not in (a, b)]; keep = [i for i in range(len(F)) if i not in rest]; pos = {i: k for k, i in enumerate(keep)}
        if [pos[a], pos[b]] != [0, 4]: continue
        # the halves: quarter j of a wall lies at the wall's corner j; those at the floor stay. Column: walls ring[k] stands on floor corners c[k], c[k+1]
        u = min(adj); c = [u]; v = [t for t, i in adj[u]][0]; p = u; u = v
        while u != c[0]: c.append(u); v = [t for t, i in adj[u] if t != p][0]; p, u = u, v
        seq = [(2 * ring.index(i) + (F[i][j] != c[ring.index(i)])) for i in keep if i in ring for j in range(4) if F[i][j] in (c[ring.index(i)], c[(ring.index(i) + 1) % 6])]
        for s in range(6):
            for d in (1, -1):
                if tuple(((x + 2 * s) if d > 0 else (-1 - x + 2 * s)) % 12 for x in seq) == tuple((x + 1) % 12 for x in WANT): out.append((a, b, tuple(rest)))
    return sorted(set(out))
if __name__ == "__main__":
    n = 0
    for p in sys.argv[1:]:
        D = json.load(open(p))
        for k, runs in D.items():
            c = Counter(); 
            for F in runs:
                n += 1
                for h in test(F): c[h] += 1
            for h, m in c.items(): print("%d of %d runs | %s | floor %d %d, far side %s | %s" % (m, len(runs), k, h[0], h[1], h[2], p.split("/")[-1]))
    print("lists tested", n)
