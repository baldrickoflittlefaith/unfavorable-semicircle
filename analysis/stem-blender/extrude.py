"""The subdivided square in the 2.78 order of faces and edges, extruded by the real Blender's editor at many memory addresses. env/bin/python -B analysis/stem-blender/extrude.py WORK RUNS SEED PARTIAL.jsonl   (started by extrude.sh, 8 runs a process, memory capped)"""
import sys, json; sys.path.insert(0, "analysis/stem-blender"); import bpy, bmesh, random; from shapes import *
W, N = sys.argv[1], int(sys.argv[2]); random.seed(int(sys.argv[3])); bpy.context.preferences.edit.use_global_undo = False; bpy.context.preferences.edit.undo_steps = 0; Q = subdivide(*PLANE, 5); g = 16; I = {}; key = lambda p: tuple(np.round(p, 7))
V = []; F = []
for q in Q:
    for p in q:
        if key(p) not in I: I[key(p)] = len(V); V.append(tuple(p))
    F.append([I[key(p)] for p in q])
net = np.array(F).reshape(4, 16, 16, 4); at = np.zeros((4, 17, 17), int)               # at[S, x, y]
for S in range(4):
    for y in range(16):
        for x in range(16): at[S, x, y], at[S, x, y + 1], at[S, x + 1, y + 1], at[S, x + 1, y] = net[S, y, x]
E = []                                                   # ccgDM_copyFinalEdgeArray
for S in range(4):
    E += [(at[S, x, 0], at[S, x + 1, 0]) for x in range(16)]
    for x in range(1, 16):
        for y in range(16): E += [(at[S, x, y], at[S, x, y + 1]), (at[S, y, x], at[S, y + 1, x])]
rim = [e for a, b in ((2, 0), (0, 1), (1, 3), (3, 2)) for e in [None] * 0]
c = [0, 1, 3, 2]; half = {}
for S in range(4): half[c[S], "x"] = [at[S, 16, y] for y in range(16, -1, -1)]; half[c[S], "y"] = [at[S, x, 16] for x in range(16, -1, -1)]    # from the corner along edge S (to the next corner), along edge S-1 (to the one before)
for a, b in ((2, 0), (0, 1), (1, 3), (3, 2)):
    S = c.index(a); fwd = c[(S + 1) % 4] == b; u = half[a, "x" if fwd else "y"]; v = half[b, "y" if fwd else "x"]; r = u + v[::-1][1:]; rim += list(zip(r, r[1:]))
E = [tuple(int(i) for i in e) for e in E + rim]; assert len(E) == len({tuple(sorted(e)) for e in E}) == 2112 and len(V) == 1089
num = {tuple(sorted(e)): i for i, e in enumerate(E[-128:])}; want = np.load(W + "/rim-rule.npy").tolist()
bpy.context.tool_settings.mesh_select_mode = (False, False, True); seen = {}; full = 0; hit = 0; good = 0; keep = []
for r in range(N):
    keep = [bpy.data.meshes.new("k") for _ in range(random.randrange(40))]; junk = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(60))]
    me = bpy.data.meshes.new("m"); bm = bmesh.new(); vs = [bm.verts.new(v) for v in V]; [bm.edges.new((vs[a], vs[b])) for a, b in E]; [bm.faces.new([vs[i] for i in f]) for f in F]; bm.to_mesh(me); bm.free(); assert [tuple(e.vertices) for e in me.edges] == E
    ob = bpy.data.objects.new("o", me); bpy.context.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; ob.select_set(True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.extrude_region_move(TRANSFORM_OT_translate=dict(value=(0, 0, .1))); bpy.ops.object.mode_set(mode="OBJECT"); P = [list(p.vertices) for p in me.polygons]; z = np.array([[me.vertices[v].co.z > .05 for v in p] for p in P]).sum(1)
    runs = [(int(a), int(n)) for a, n in zip(z[np.r_[True, z[1:] != z[:-1]]], np.diff(np.r_[np.flatnonzero(np.r_[True, z[1:] != z[:-1]]), len(z)]))]; seen[str(runs)] = seen.get(str(runs), 0) + 1
    ctr = lambda p: np.mean([me.vertices[v].co[:2] for v in p], 0); same = np.allclose([ctr(p) for p in P[:1024]], Q.mean(1)[:, :2], atol=1e-5), np.allclose([ctr(p) for p in P[1024:2048]], Q.mean(1)[:, :2], atol=1e-5)
    side = []; pos = {key3: i for key3, i in ((tuple(np.round(np.array(V[a][:2]) + V[b][:2], 5)), i) for (a, b), i in num.items())}
    for p in P[2048:]: side.append(pos[tuple(np.round(np.sum([me.vertices[v].co[:2] for v in p], 0) / 2, 5))])
    n = same_sides = sum(a == b for a, b in zip(side, want)); good += all(same); k = [np.roll(want, -j).tolist() for j in range(128)]; hit += side == want; full += side in k; last = side
    if r == 0: sides0, corners0 = side, (P[1024], P[0], [[round(c, 3) for c in me.vertices[v].co] for v in P[2048]])
    bpy.data.objects.remove(ob); bpy.data.meshes.remove(me)
    for m in keep: bpy.data.meshes.remove(m)
open(sys.argv[4], "a").write(json.dumps(dict(version=bpy.app.version_string, runs=N, lists=seen, order=good, turned=full, exact=hit, sides0=sides0, corners0=corners0)) + "\n")
import resource; print("peak memory, MB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
