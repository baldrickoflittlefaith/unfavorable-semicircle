"""Undo single subdivisions; twins. python -B look.py WORK/cages.json"""
import sys, json
C = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else []; part = lambda p: [c for q, c, w in C if q == p]
def undo(F):
    out = []; i = 0
    while i < len(F):
        j = i
        while j < len(F) and F[j][0] == F[i][0]: j += 1
        g = F[i:j]; n = len(g)
        if n < 3 or any(len(f) != 4 for f in g) or any(g[k][3] != g[(k + 1) % n][1] for k in range(n)): return None, i
        out.append([f[2] for f in g]); i = j
    return out, len(F)
def name(F): r = {}; return [[r.setdefault(x, len(r)) for x in f] for f in F]
if __name__ == "__main__":
    for ps in ([4, 5, 28], list(range(6, 26)), [30, 31, 32], [33, 34]): print("same list, corners in order:", ps, all(name(part(p)) == name(part(ps[0])) for p in ps))
    for p in sorted({q for q, c, w in C}):
        F = part(p); k = 0
        while len(F) > 1:
            G, at = undo(F)
            if G is None: break
            F = G; k += 1
        print("part %d: %d faces; undone %d times -> %d faces" % (p, len(part(p)), k, len(F)), "" if k == 0 else name(F))
        if k == 0 and p in (35,): print(name(F))
