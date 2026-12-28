"""Test B: same list of faces, corner for corner. python -B compare.py WORK/cages.json WORK/built.json"""
import sys, json; from look import undo, name; from collections import Counter
C = json.load(open(sys.argv[1])); D = json.load(open(sys.argv[2])); L = D["lists"]; part = lambda p: [c for q, c, w in C if q == p]
flip = lambda F: [[f[0]] + f[:0:-1] for f in F]                    # the other direction, first corner kept
def full(A, B): return len(A) == len(B) and name(A) == name(B)
def order(A, B):
    """same order of faces, start corners free: is there a renaming? (search over the start of each face)"""
    if len(A) != len(B) or [len(f) for f in A] != [len(f) for f in B]: return False
    def go(i, m, inv):
        if i == len(A): return True
        n = len(A[i])
        for s in range(n):
            g = B[i][s:] + B[i][:s]; m2 = dict(m); v2 = dict(inv)
            if all(m2.setdefault(a, b) == b and v2.setdefault(b, a) == a for a, b in zip(A[i], g)) and go(i + 1, m2, v2): return True
        return False
    return go(0, {}, {})
def score(A, B):
    """most faces from the start that agree in full"""
    a, b = name(A), name(B); k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]: k += 1
    return k
T = {"cube (part 29)": part(29), "box 1x1x3 (part 6)": part(6), "drum (part 28)": part(28)}
g, _ = undo(flip(part(30))); T["rod (part 30), one subdivision undone, other direction"] = g; g, _ = undo(part(33)); g, _ = undo(g); T["open box (part 33), two undone"] = g
if __name__ == "__main__":
    print("Blender", D["version"], "| shapes built:", len(L))
    for n, A in T.items():
        if A is None: print(n, "could not be undone"); continue
        same = [k for k in L if len(L[k]) == len(A)]; hit = []
        print("\n%s: %d faces; tried %d built lists of that size" % (n, len(A), len(same)))
        for k in same:
            for d, B in (("as built", L[k]), ("turned over", flip(L[k]))):
                f, o = full(A, B), order(A, B)
                if f or o: hit.append(k); print("   %-14s %s | %s" % ("CORNER FOR CORNER" if f else "order only", d, k))
        if not hit: print("   none. most faces agreeing from the start:", max((max(score(A, L[k]), score(A, flip(L[k]))), k) for k in same) if same else "-")
        if len(A) < 41: print("   sent:", name(A))
    old = {"2.70": [[4,5,1,0],[5,6,2,1],[6,7,3,2],[7,4,0,3],[0,1,2,3],[7,6,5,4]], "2.75 to 2.77": [[1,3,2,0],[3,7,6,2],[7,5,4,6],[5,1,0,4],[0,2,6,4],[5,7,3,1]], "2.78 to 4.2": [[0,1,3,2],[2,3,7,6],[6,7,5,4],[4,5,1,0],[2,6,4,0],[7,3,1,5]]}
    print("\ncube tables in Blender's source against part 29:")
    for k, B in old.items(): print("  %-13s corner for corner %s (turned over %s); order only %s (%s)" % (k, full(T["cube (part 29)"], B), full(T["cube (part 29)"], flip(B)), order(T["cube (part 29)"], B), order(T["cube (part 29)"], flip(B))))
