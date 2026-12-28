"""Second check. Corners are renamed in the order in which they first appear in a list of faces. Two lists are the same model, face for face and corner for corner, only if the renamed lists are identical. No fitting, no choice of a first side.
   python lead_check.py cages.json drum.json     (CULLET's larger faces; the 106 cylinders and cones listed by Blender 2.79b)"""
import sys, json, random, collections
def canon(F):
    m = {}; return [tuple(m.setdefault(v, len(m)) for v in f) for f in F]
C = json.load(open(sys.argv[1])); P = collections.defaultdict(list)
for q in C: P[q[0]].append(q[1])
D = [p for p in P if len(P[p]) == 130]; print("parts with 130 larger faces:", D, "| corners a face:", collections.Counter(map(len, P[D[0]])))
B = json.load(open(sys.argv[2])); T = {p: canon(P[p]) for p in D}; print("the three drums have one list:", len({tuple(t) for t in T.values()}) == 1)
hit = {p: [n for n, F in B.items() if canon(F) == T[p]] for p in D}
for p in D: print("part", p, "| candidates of", len(B), "identical to it:", len(hit[p]))
print(*("   " + n for n in hit[D[0]]), sep="\n")
F = B[hit[D[0]][0]]; print("numbers that must agree:", sum(map(len, F))); r = random.Random(1); print("control, the same faces each begun at a random corner, or two neighbours in the list exchanged: identical in", sum(canon([f[(k := r.randrange(len(f))):] + f[:k] for f in F]) == T[D[0]] for _ in range(1000)) + sum(canon(F[:i] + [F[i + 1], F[i]] + F[i + 2:]) == T[D[0]] for i in range(129)), "of 1129")
