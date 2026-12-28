"""Is the order of the side faces that of a hash table of addresses? python -B hash.py WORK/cages.json WORK/extrude.json"""
import sys, json, itertools
def groups(F, tops=20):
    """boxes of 14 faces: (box, side of the square) of each face, grouped in runs: squares/lids and sides. F: faces; first 20 are the squares"""
    par = {}
    def find(a):
        while par.setdefault(a, a) != a: a = par[a]
        return a
    for f in F:
        for v in f[1:]: par[find(v)] = find(f[0])
    box = {find(f[0]): i for i, f in enumerate(F[:20])}; base = [set(f) for f in F[:20]]
    # climb: which edge of the square a side face stands on
    up = [{(f[k]): k for k in range(4)} for f in F[:20]]; done = {}; todo = [f for f in F[20:]]; lab = {}
    lev = {v: 0 for f in F[:20] for v in f}; col = {v: k for f in F[:20] for k, v in enumerate(f)}
    ch = True; E = {}
    for f in F:
        for a, b in zip(f, f[1:] + f[:1]): E.setdefault(a, set()).add(b); E.setdefault(b, set()).add(a)
    cur = [v for f in F[:20] for v in f]
    while cur:
        nx = []
        for v in cur:
            for w in E[v]:
                if w not in lev and not any(set((v, w)) <= b for b in base): lev[w] = lev[v] + 1; col[w] = col[v]; nx.append(w)
        cur = nx
    out = []
    for f in F:
        l = [lev[v] for v in f]; b = box[find(f[0])]
        if max(l) == min(l): out.append((l[0], b, -1))
        else: c = sorted({col[v] for v in f}); out.append(("%d-%d" % (min(l), max(l)), b, {(0, 1): 0, (1, 2): 1, (2, 3): 2, (0, 3): 3}[tuple(c)]))
    return out
def test(seq, step, size, perms=None):
    """seq: (box, side) in list order. Is there a shift, a direction, an order of the four sides that gives it?"""
    n = len(seq); best = 0; hit = []
    for pm in perms or itertools.permutations(range(4)):
        i = [4 * b + pm[s] for b, s in seq]
        for d in (1, -1):
            p = [d * step * k % size for k in i]
            if len(set(p)) < n: continue
            q = [(b - a) % size for a, b in zip(p, p[1:] + p[:1])]          # ascending round the circle: the gaps add up to one turn
            if sum(q) == size: hit.append((pm, d))
    return hit
def groups_runs(F):
    runs = []
    for l, b, s in groups(F):
        if runs and runs[-1][0] == l: runs[-1][1].append((b, s))
        else: runs.append((l, [(b, s)]))
    return runs
def report(nm, F):
    g = groups(F); runs = []
    for l, b, s in g:
        if runs and runs[-1][0] == l: runs[-1][1].append((b, s))
        else: runs.append((l, [(b, s)]))
    print("\n%s\n  levels in list order: %s" % (nm, ", ".join("%s x %d" % (l, len(r)) for l, r in runs)))
    for l, r in runs:
        if len(r) == 80 and "-" in str(l):
            h = test(r, 5, 131); print("  sides %s: rule 5 modulo 131, all 80 places: %s %s" % (l, bool(h), h[:2])); last = r
    return runs
if __name__ == "__main__":
    C = json.load(open(sys.argv[1])); F = [c for p, c, w in C if 6 <= p <= 25]; R = report("CULLET, 20 small boxes", F); D = json.load(open(sys.argv[2])); first = next(r for l, r in R if len(r) == 80)
    for r in D["runs"]: report("Blender %s, squares extruded three times%s, memory %d" % (D["version"], ", saved between" * r["saved"], r["pad"]), r["faces"])
    pm = [p for p in itertools.permutations(range(4))]; ok = [(s, m) for m in range(81, 401) for s in range(1, m) if test(first, s, m, pm)]
    print("\nrival tables for CULLET's first 80: pairs (step, size) that give the order, of %d tried: %d" % (sum(m - 1 for m in range(81, 401)), len(ok)), ok[:60])
    prime = [5, 11, 17, 37, 67, 131, 257, 521, 1031]; print("  of these with a size from Blender's own list of primes:", [x for x in ok if x[1] in prime])
    print("\nBOX NUMBERS ALONE (fourth addition)")
    def boxes(seq, step, size):
        """the 80 places of the rule, each 4 to a box, sorted from some start: does the list of box numbers come out?"""
        want = [b for b, s in seq]; r = 0
        for d in (1, -1):
            o = sorted(range(80), key=lambda k: d * step * k % size); 
            if len({step * k % size for k in range(80)}) < 80: return 0
            got = [k // 4 for k in o]; r += any(got[k:] + got[:k] == want for k in range(80))
        return r
    print("CULLET, sides 0-1, 5 modulo 131:", boxes(first, 5, 131), "| Blender runs:", [boxes(next(r for l, r in groups_runs(x["faces"]) if len(r) == 80), 5, 131) for x in D["runs"]])
    ok = [(s, m) for m in range(81, 401) for s in range(1, m) if boxes(first, s, m)]; print("  pairs (step, size) that give the order, of 76640: %d; with a size from Blender's primes:" % len(ok), [x for x in ok if x[1] in prime], "| all sizes:", sorted({x[1] for x in ok}))
    eo = {b: [] for b in range(20)}; o = [b for b, s in first]
    # order of the edges in each square: numbers 4b..4b+3 stand on the circle in steps of 5; read off from the places
    for d in (1, -1):
        q = sorted(range(80), key=lambda k: d * 5 * k % 131)
        for k in range(80):
            if [x // 4 for x in q[k:] + q[:k]] == o: num = {x: s for x, (b, s) in zip(q[k:] + q[:k], first)}; json.dump([[num[4 * b + j] for j in range(4)] for b in range(20)], open(sys.argv[2].replace("extrude", "edges"), "w")); print("  edges of each square, in order (direction %d):" % d, " ".join("%d%d%d%d" % tuple(num[4 * b + j] for j in range(4)) for b in range(20)))
