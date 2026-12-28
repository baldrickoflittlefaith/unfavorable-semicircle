"""Twenty squares with CULLET's order of edges, extruded three times by the real Blender's extrude at many memory addresses; all 280 faces against CULLET's.
env/bin/python -B replay.py WORK/cages.json WORK/edges.json RUNS [plain]   ("plain": control, every square's edges listed 0 1 2 3)"""
import bpy, bmesh, sys, json, random; from look import name
C = json.load(open(sys.argv[1])); want = name([c for p, c, w in C if 6 <= p <= 25]); EO = json.load(open(sys.argv[2])); N = int(sys.argv[3]); random.seed(1)
if len(sys.argv) > 4: EO = [[0, 1, 2, 3]] * 20
from hash import groups, groups_runs
sent = [c for p, c, w in C if 6 <= p <= 25]; low = [(f, b) for f, (l, b, s) in zip(sent, groups(sent)) if l == "0-1"]; turned = [None] * 20
for f, b in low: turned[b] = int(not (f[0] in sent[b] and f[1] in sent[b])); assert turned[b] in (0, 1)
assert all(turned[b] == int(not (f[0] in sent[b] and f[1] in sent[b])) for f, b in low)
print("boxes turned over (from the first 80 sides):", turned)
V, E, F = [], [], []
for b in range(20):
    V += [(3 * b, 0, 0), (3 * b + 1, 0, 0), (3 * b + 1, 1, 0), (3 * b, 1, 0)]; c = [4 * b, 4 * b + 1, 4 * b + 2, 4 * b + 3]      # p0 p1 p2 p3, seen from above against the clock
    if turned[b]: q = [c[0], c[3], c[2], c[1]]; F.append(tuple(q)); o = q
    else: F.append(tuple(c)); o = [c[0], c[3], c[2], c[1]]                                                                       # o: corners of the square as it comes out
    E += [tuple(sorted((o[s], o[(s + 1) % 4]))) for s in EO[b]]
for b in range(0): V += [(3 * b, 0, 0), (3 * b + 1, 0, 0), (3 * b + 1, 1, 0), (3 * b, 1, 0)]; F.append((4 * b, 4 * b + 3, 4 * b + 2, 4 * b + 1)); E += [(4 * b + s, 4 * b + (s + 1) % 4) for s in EO[b]]
me = bpy.data.meshes.new("m"); me.from_pydata(V, E, F); st = {}; keep = []; lens = set(); out = bpy.data.meshes.new("o")
def rounds(g): return g[40:120], g[20:40][::-1] + g[140:200], g[120:140][::-1] + g[220:280]
def rot(x, y):
    """where in CULLET's round this one starts, if it is the same round; else None and the most places that agree"""
    k = max(range(80), key=lambda k: sum(a == b for a, b in zip(x, y[k:] + y[:k]))); n = sum(a == b for a, b in zip(x, y[k:] + y[:k])); return k if n == 80 else -n
ring = {}
ST = [(0, 20), (20, 40), (40, 120), (120, 140), (140, 200), (200, 220), (220, 280)]; hits = {}
def lab(F):
    """corners named by box, corner of the square below, level"""
    col = {}; lev = {}; bx = {}; cur = []; E = {}
    for f in F:
        for a, b in zip(f, f[1:] + f[:1]): E.setdefault(a, set()).add(b); E.setdefault(b, set()).add(a)
    for i, f in enumerate(F[:20]):
        for k, v in enumerate(f): col[v], lev[v], bx[v] = k, 0, i; cur.append(v)
    while cur:
        nx = []
        for v in cur:
            for w in E[v]:
                if w not in lev: lev[w], col[w], bx[w] = lev[v] + 1, col[v], bx[v]; nx.append(w)
        cur = nx
    return [[(bx[v], col[v], lev[v]) for v in f] for f in F]
LW = lab(want); starts = set(); RW = rounds(LW)
for t in range(N):
    while len(keep) < (n := random.randrange(300)): x = bmesh.new(); x.from_mesh(me); keep.append(x)     # other meshes in memory: they only move the addresses
    random.shuffle(keep)
    while len(keep) > n: keep.pop().free()
    saved = t % 2; b = bmesh.new(); b.from_mesh(me); fs = list(b.faces)
    for k in range(3):
        g = fs + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts}); r = bmesh.ops.extrude_face_region(b, geom=g)["geom"]; bmesh.ops.translate(b, vec=(0, 0, 1), verts=[x for x in r if isinstance(x, bmesh.types.BMVert)]); fs = [x for x in r if isinstance(x, bmesh.types.BMFace)]
        if saved: b.to_mesh(out); b.free(); b = bmesh.new(); b.from_mesh(out); b.faces.ensure_lookup_table(); fs = [f for f in b.faces if all(abs(v.co.z - k - 1) < .01 for v in f.verts)]
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.verts.index_update(); got = [[l.vert.index for l in f.loops] for f in b.faces]; b.free(); lens.add(len(got)); got = name(got)
    if got == want: json.dump(got, open(sys.argv[2].replace('edges', 'replayed'), 'w'))
    if t == 0: print("first square out:", got[0], "sent:", want[0], "faces", len(got))
    # blocks: does the block hold the same faces, corner for corner, once the corners are named by their place in their own box?
    g = lab(got); starts.add(LW[40:120].index(g[40]) if g[40] in LW[40:120] else -1)
    for a, z in ST: hits[(saved, a, z)] = hits.get((saved, a, z), 0) + (g[a:z] == LW[a:z])
    R = [rot(x, y) for x, y in zip(rounds(g), RW)]; ring.setdefault(saved, []).append(tuple(R))
    pre = next((i for i, (a, c) in enumerate(zip(got, want)) if a != c), 280); st.setdefault(saved, []).append(pre)
for s in st: print("edges %s | %s | runs %d | all 280 faces, corner for corner: %d | same from the start, most: %d" % ("plain" if len(sys.argv) > 4 else "as read from CULLET", ("one go", "saved between")[s], len(st[s]), sum(x == 280 for x in st[s]), max(st[s])), "| faces", lens)
for (sv, a, z), h in hits.items(): print("   %s, faces %3d to %3d the same: %d runs" % (("one go", "saved between")[sv], a, z - 1, h))
print("   different starting places met:", len(starts), "of 80")
from collections import Counter
for sv, r in ring.items():
    print("   %s: rounds of 80 that are CULLET's, corner for corner, start free: lower %d, middle %d, upper %d of %d runs; starts met %s; CULLET's own start met in %s runs; all three at once %d" % (("one go", "saved between")[sv], *[sum(x[i] >= 0 for x in r) for i in range(3)], len(r), [len({x[i] for x in r if x[i] >= 0}) for i in range(3)], [sum(x[i] == 0 for x in r) for i in range(3)], sum(x == (0, 0, 0) for x in r)))
    print("      worst agreement where not:", [min([-x[i] for x in r if x[i] < 0], default="-") for i in range(3)], "| starts, commonest:", Counter(r).most_common(3))
