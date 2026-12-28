"""belt_long.py STRANDS.pkl PUB.pkl VOCAB.pkl : long names only; version of the engine from the names. Marks: CHECKS.txt, step 3b"""
import sys, io, contextlib
src = open("belt_names.py").read().split("H = [(n, k, a")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
ST = [x for x in ST if len(x[3]) >= 12]; R = lambda c, w: [(n, k, a, *r) for n, k, a, h in ST for r in [name(h, c[len(h)], w[len(h)])] if r]; H = R(C, by)
SC = {n: rng.permuted(c, axis=1) for n, c in C.items() if n >= 12}; SW = {n: ["".join(map(chr, r.astype(int))) for r in c] for n, c in SC.items()}; sh = R(SC, SW); bk = [r for _, _, _, h in ST for r in [name(h[::-1].copy(), C[len(h)], by[len(h)])] if r]
print("strings of 12 to 60 letters", len(ST), "named", len(H), "| shuffled names, same tests", len(sh), "| backwards", len(bk))
ver = collections.Counter(v[0] for v in q); g = collections.defaultdict(list); [g[x[3]].append(x) for x in H]
print("versions of the public indexes:", sorted(ver.items()))
for w, v in sorted(g.items(), key=lambda t: -len(t[1])):
    k = collections.Counter(p[0] for p in q if w.encode() in p[1]); print("  %-44s %3d strings, best %.1f next %.1f | strand and place %s | public: %s" % (w, len(v), min(x[4] for x in v), min(v, key=lambda x: x[4])[5], [(x[0], x[2]) for x in v][:4], {a: "%d/%d" % (b, ver[a]) for a, b in sorted(k.items()) if ver[a] >= 5}))
A, B, D = b"Collision Handling Override", b"ESpawnActorCollisionHandlingMethod", b"AdjustIfPossibleButDontSpawnIfColliding"; d1 = collections.Counter(); d2 = collections.Counter()
for p in q:
    i, j, k = p[1].find(A), p[1].find(B), p[1].find(D)
    if i >= 0 and j >= 0: d1[j - i] += 1
    if j >= 0 and k >= 0: d2[k - j] += 1
print("distance in public indexes: pin name to its kind", d1.most_common(5), "| kind to the value", d2.most_common(5))
