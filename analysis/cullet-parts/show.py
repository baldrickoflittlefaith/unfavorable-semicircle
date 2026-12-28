"""The larger faces of each kind, in the order sent; subdivisions undone. python -B show.py WORK/cages.json part ... -> text"""
import sys, json
C = json.load(open(sys.argv[1])); part = lambda p: [c for q, c, w in C if q == p]; flip = lambda F: [[f[0]] + f[:0:-1] for f in F]
def name(F): r = {}; return [[r.setdefault(x, len(r)) for x in f] for f in F]
def undo(F):
    out = []; i = 0
    while i < len(F):
        j = i
        while j < len(F) and F[j][0] == F[i][0]: j += 1
        g = F[i:j]; n = len(g)
        if n < 3 or any(len(f) != 4 for f in g) or any(g[k][3] != g[(k + 1) % n][1] for k in range(n)): return None, i
        out.append([f[2] for f in g]); i = j
    return out, len(F)
if __name__ == "__main__":
    for p in map(int, sys.argv[2:]):
        F = part(p); print("part", p, len(F), "faces | undo as sent stops at", undo(F)[1], "turned over", undo(flip(F))[1])
        for i, f in enumerate(name(F)): print("  %3d %s" % (i, " ".join(map(str, f))))
