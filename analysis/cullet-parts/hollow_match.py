"""Three rounds of eight sides of the hollow body. python -B hollow_match.py WORK/cages.json WORK/hollow.json"""
import sys, json; from match import *; from collections import Counter
def body(F, cap, sets, stop=()):
    """sides named by the edge of the cap they stand under: (quarter, which edge of it), first corner and direction"""
    E = {}
    for i, f in enumerate(F):
        for k in range(len(f)): E.setdefault(frozenset((f[k], f[(k + 1) % len(f)])), []).append(i)
    capv = {v for i in cap for v in F[i]}; col = {}; vn = {}
    for q, i in enumerate(cap):
        for k in range(4): vn.setdefault(F[i][k], (q, k))
    rim = [e for i in cap for k in range(4) for e in (frozenset((F[i][k], F[i][(k + 1) % 4])),) if sum(j in cap for j in E[e]) == 1]; names = {}
    for e in rim:
        cur = e; prev = [j for j in E[e] if j in cap][0]; top = {v: vn[v] for v in e}
        while True:
            nx = [j for j in E[cur] if j != prev]
            if not nx or len(F[nx[0]]) != 4 or nx[0] in names or nx[0] in stop: break
            j = nx[0]; f = F[j]; low = [v for v in f if v not in cur]; m = dict(top)
            for v in low: 
                a = [w for w in cur if frozenset((v, w)) in E and any(f[k] == v and f[(k + 1) % 4] == w or f[k] == w and f[(k + 1) % 4] == v for k in range(4))][0]; m[v] = top[a]
            names[j] = tuple((m[v], v in cur) for v in f); prev = j; cur = frozenset(low); top = {v: m[v] for v in low}
            if len(names) > 300: break
    return [[names.get(i) for i in s] for s in sets]
def turn(x, y): return next((k for k in range(len(x)) if x == y[k:] + y[:k]), None)
if __name__ == "__main__":
    C = json.load(open(sys.argv[1])); T = [c for q, c, w in C if q in (1, 2, 3)]; TS = [[3, 2, 1, 0, 8, 9, 10, 11], [7, 6, 5, 4, 32, 33, 34, 35], [31, 30, 29, 28, 40, 41, 42, 43]]; TC = [36, 37, 38, 39]
    t = [body(X, TC, TS) for X in (T, flip(T))]; assert all(None not in s for s in t[0]); D = json.load(open(sys.argv[2]))
    # a run: faces 0-3 square, 4-7 first cap, 8-15 sides, 16-19 second cap, 20-23 more sides, 24-27 last cap, 28-31 more sides
    BS = [list(range(8, 16)), [7, 6, 5, 4, 20, 21, 22, 23], [19, 18, 17, 16, 28, 29, 30, 31]]; BC = [24, 25, 26, 27]
    print("CULLET, sides by (quarter of the cap, corner):", [[n[0][0] for n in s] for s in t[0]])
    for k, runs in D.items():
        c = Counter(); al = 0; same = Counter()
        for F in runs:
            assert len(F) == 32; b = body(F, BC, BS, (0, 1, 2, 3)); best = max(([turn(x, y) for x, y in zip(b, u)] for u in t), key=lambda r: sum(z is not None for z in r)); al += all(z is not None for z in best); same[tuple(best)] += 1; c[max(sum(set(x) == set(y) for x, y in zip(b, u)) for u in t)] += 1
        print("%-42s runs %d | all three rounds CULLET's %d | all 24 sides and the start of each round too %d | rounds with the right sides and corners in any order: %s | commonest %s" % (k, len(runs), al, same[(0, 0, 0)], dict(c), same.most_common(2)))
