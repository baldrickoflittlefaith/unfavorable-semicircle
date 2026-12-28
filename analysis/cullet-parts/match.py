"""A part's list against built lists. python -B match.py WORK/cages.json WORK/x.json PART[:undo[:flip]]"""
import sys, json, random; from show import part, name, flip, undo
def target(p, k=0, fl=0):
    F = part(p)
    if fl: F = flip(F)
    for _ in range(k): F, _n = undo(F); assert F
    return F
def share(A, B):
    """most faces that are the same at the same place, over one renaming grown from each face as seed"""
    n = min(len(A), len(B)); best = 0
    for s in range(n):
        if len(A[s]) != len(B[s]): continue
        m = dict(zip(A[s], B[s])); v = dict(zip(B[s], A[s])); ch = True; good = {s}; bad = set()
        while ch:
            ch = False
            for i in range(n):
                if i in good or i in bad or len(A[i]) != len(B[i]): continue
                k = [a in m for a in A[i]]
                if sum(k) < 2 : continue
                if all((m[a] == b) if a in m else (b not in v) for a, b in zip(A[i], B[i])): good.add(i); ch = True; [(m.__setitem__(a, b), v.__setitem__(b, a)) for a, b in zip(A[i], B[i])]
                else: bad.add(i)
        best = max(best, len(good))
        if best == n: break
    return best
def full(A, B): return len(A) == len(B) and name(A) == name(B)
def order(A, B):
    """same order of faces, first corners free"""
    if [len(f) for f in A] != [len(f) for f in B]: return False
    def go(i, m, v):
        while i < len(A):
            ok = []
            for s in range(len(A[i])):
                g = B[i][s:] + B[i][:s]; m2 = dict(m); v2 = dict(v)
                if all(m2.setdefault(a, b) == b and v2.setdefault(b, a) == a for a, b in zip(A[i], g)): ok.append((m2, v2))
            if not ok: return False
            if len(ok) == 1: m, v = ok[0]; i += 1; continue
            return any(go(i + 1, *x) for x in ok)
        return True
    return go(0, {}, {})
def report(T, L, top=6):
    R = []
    for k, B in L.items():
        for d, X in (("", B), (" | turned over", flip(B))): R.append((share(T, X), len(B), full(T, X), len(T) == len(B) and order(T, X), k + d))
    R.sort(key=lambda r: (-r[2], -r[3], -r[0])); print("faces of the part: %d | lists compared: %d (each in two directions) | of the same length: %d" % (len(T), len(L), sum(len(B) == len(T) for B in L.values())))
    for r in [r for r in R if r[2] or r[3]] + [r for r in R if not (r[2] or r[3])][:top]: print("  %4d of %d in place %s%s | %s" % (r[0], len(T), "FULL " if r[2] else "", "order" if r[3] and not r[2] else "", r[4]))
    random.seed(1); s = []
    for _ in range(200): X = [list(f) for f in T]; random.shuffle(X); s.append(share(T, X))
    print("  the part's own faces in shuffled order, 200 times: most in place", max(s), "| best list that is not FULL:", next((r[0], r[4]) for r in R if not r[2]))
if __name__ == "__main__":
    a = [int(x) for x in sys.argv[3].split(":")]; T = target(*a); report(T, json.load(open(sys.argv[2])))
