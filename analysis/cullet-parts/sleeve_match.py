"""The sleeve's 108 faces against the built ones: in full, and batch by batch with the start of each round free. python -B sleeve_match.py WORK/cages.json WORK/sleeve.json"""
import sys, json; from match import *; from collections import Counter
def label(F):
    """each face: row from the rim of the halves, column counted from face 4 toward face 6; its corners named so too, in order"""
    E = {}
    for i, f in enumerate(F):
        for k in range(4): E.setdefault(frozenset((f[k], f[(k + 1) % 4])), []).append(i)
    N = {}
    for e in E: a, b = e; N.setdefault(a, set()).add(b); N.setdefault(b, set()).add(a)
    rim = {}; [(rim.setdefault(a, []).append(b), rim.setdefault(b, []).append(a)) for e, x in E.items() if len(x) == 1 for a, b in (tuple(e),)]
    s = [v for v in F[4] if v in rim]
    if len(s) != 2 or not any(x in rim for x in F[6]): return None
    # the ring starts with face 4: from its first rim corner in the direction in which face 6 is nearest
    def walk(u, v):
        L = [u, v]
        while True:
            n = [x for x in rim[L[-1]] if x != L[-2]]
            if n[0] == L[0]: return L
            L.append(n[0])
    best = None
    for u, v in (s, s[::-1]):
        L = walk(u, v); six = min(L.index(x) for x in F[6] if x in rim)
        if best is None or six < best[0]: best = (six, L)
    cur = best[1]; pos = {v: (0, i) for i, v in enumerate(cur)}; row = 0
    if len(cur) != 12: return None
    while True:
        nx = [[u for u in N[v] if u not in pos] for v in cur]
        if not all(len(x) == 1 for x in nx): break
        row += 1; cur = [x[0] for x in nx]; [pos.__setitem__(v, (row, i)) for i, v in enumerate(cur)]
    return [tuple(pos.get(v) for v in f) for f in F] if len(pos) == len(N) else None
# places in the order in which Blender wrote them: freed places last first, then new ones
B = {"the 12 halves": list(range(4, 10)) + list(range(14, 20)), "1st 12 sides": [13, 12, 11, 10, 3, 2, 1, 0, 28, 29, 30, 31], "2nd 12 sides": list(range(27, 19, -1)) + [40, 41, 42, 43], "3rd 12 sides": list(range(39, 31, -1)) + [52, 53, 54, 55],
     "24 sides, 1st ring": [67, 66, 65, 64] + list(range(51, 43, -1)) + list(range(72, 84)), "last 12 (cap, order of the 4th sides)": list(range(84, 96)), "24 sides, 2nd ring": [71, 70, 69, 68] + list(range(63, 55, -1)) + list(range(96, 108))}
def turn(x, y):
    for k in range(len(x)):
        if x == y[k:] + y[:k]: return k
    return None
if __name__ == "__main__":
    T = target(0); D = json.load(open(sys.argv[2])); LT = {0: label(T), 1: label(flip(T))}; tot = sum(map(len, D.values())); print("starts", len(D), "runs", tot, "faces in each", Counter(len(G) for v in D.values() for G in v)); R = []
    for k, runs in D.items():
        c = Counter(); fullest = 0; st = {b: Counter() for b in B}; al = 0
        for G in runs:
            g = label(G)
            if g is None: c["no label"] += 1; continue
            bestt = None
            for t in (0, 1):
                q = {b: (turn([g[i] for i in ix], [LT[t][i] for i in ix]), sum(g[i] == LT[t][i] for i in ix), sum(1 for i in ix if g[i] in [LT[t][j] for j in ix])) for b, ix in B.items()}; s = sum(x[0] is not None for x in q.values())
                if bestt is None or s > bestt[0]: bestt = (s, q, sum(x[1] for x in q.values()))
            s, q, inpl = bestt; al += s == 7; fullest = max(fullest, inpl)
            for b in B: c[b] += q[b][0] is not None; c[b + " in place"] += q[b][0] == 0; st[b][q[b][0]] += 1; c[b + " set"] += q[b][2] == len(B[b])
        R.append((al / len(runs), sum(c[b] for b in B), fullest, k, c, len(runs), st))
    R.sort(key=lambda r: r[:3], reverse=True)
    for al, x, fu, k, c, n, st in R[:int(sys.argv[3]) if len(sys.argv) > 3 else 6]:
        print("\n%s | %d runs | all seven batches the sleeve's, start of each round free: %d | most faces in place in one run: %d of 108" % (k, n, round(al * n), fu))
        for b in B: print("   %-40s same round %3d | start too %3d | right faces and first corners, any order %3d" % (b, c[b], c[b + " in place"], c[b + " set"]))
    print("\nstarts with all seven batches in every run:", sum(r[0] == 1 for r in R), "of", len(R))
