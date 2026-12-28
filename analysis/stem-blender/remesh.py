"""Part C: STEM's disc C against the thickened square after Blender's Remesh, run in the real Blender. env/bin/python -B analysis/stem-blender/remesh.py WORK > analysis/stem-blender/remesh.txt"""
import sys; sys.path.insert(0, "analysis/stem-blender"); import bpy, bmesh, itertools; from collections import Counter; from shapes import *; from data import rounds, local, turn
W = sys.argv[1]; Q = subdivide(*PLANE, 5); I = {}; P = []; F = []
for q in Q:
    f = []
    for p in q:
        k = tuple(np.round(p, 7))
        if k not in I: I[k] = len(P); P.append(tuple(p))
        f.append(I[k])
    F.append(f)
n = len(P); cnt = Counter(tuple(sorted(e)) for f in F for e in zip(f, f[1:] + f[:1])); out = [e for f in F for e in zip(f, f[1:] + f[:1]) if cnt[tuple(sorted(e))] == 1]
SOLID = [f[::-1] for f in F] + [[i + n for i in f] for f in F] + [[a, b, b + n, a + n] for a, b in out]; P = np.array(P); thick = lambda t: np.r_[P, P + [0, 0, t]] - [0, 0, t / 2]
def remesh(V, F, mode, depth, scale):
    me = bpy.data.meshes.new("p"); me.from_pydata([tuple(v) for v in V], [], F); ob = bpy.data.objects.new("p", me); bpy.context.collection.objects.link(ob); m = ob.modifiers.new("r", "REMESH"); m.mode = mode; m.octree_depth = depth; m.scale = scale
    e = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); g = e.to_mesh(); c = np.array([p.center[:] for p in g.polygons]); e.to_mesh_clear(); bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); return c
if __name__ == "__main__":
    print("Blender", bpy.app.version_string); res = []
    for t in (.02, .04, .06, .1, .15, .2, .3):
        for mode, d, s, r in itertools.product(("BLOCKS", "SMOOTH", "SHARP"), (4, 5, 6), (.9, .99), (0, 15, 30, 45)):
            a = np.radians(r); z = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]); res.append((len(remesh(thick(t) @ z.T, SOLID, mode, d, s)), d, s, t, r, mode))
    N = Counter((x[1], x[2], x[4]) for x in res if x[0] == 1446); print(len(res), "settings; exactly 1,446 faces (depth, scale, turn: number of settings):", dict(N)); print("numbers of faces nearest to it:", sorted({x[0] for x in res}, key=lambda v: abs(v - 1446))[:6])
    X, s, _ = local(rounds().mean(2)[:3], 15577, 1446); miss = lambda c: np.sqrt(((turn(X, c)[0](c) - X) ** 2).sum(1).mean()); o = []
    rot = [np.diag(d) @ p for p in (np.array(p) for p in itertools.permutations(np.eye(3))) for d in itertools.product((1, -1), repeat=3) if np.linalg.det(np.diag(d) @ p) > 0]
    for t, mode, (k, r) in itertools.product((.02, .04, .06, .08, .1), ("BLOCKS", "SMOOTH", "SHARP"), enumerate(rot)):
        c = remesh(thick(t) @ r.T, SOLID, mode, 5, .9)
        if len(c) == 1446: o.append((miss(c), t, mode, k, c))
    o.sort(key=lambda x: x[0]); b = o[0]; print(f"places in order, {len(o)} lists of 1,446 (thickness, mode, 24 ways the disc can lie in the boxes); noise {s:.3f} levels; best miss {b[0]:.3f} = {b[0]/s:.2f} x noise, thickness {b[1]}, {b[2]}, way {b[3]}")
    print("best by thickness:", {t: round(float(min(x[0] for x in o if x[1] == t)), 3) for t in (.02, .04, .06, .08, .1)}, " by mode:", {m: round(float(min(x[0] for x in o if x[2] == m)), 3) for m in ("BLOCKS", "SMOOTH", "SHARP")}); w = {}; [w.setdefault(x[3], x[0]) for x in o]; print("best by way:", sorted(round(float(v), 2) for v in w.values()))
    print("slid by -50 -10 -2 -1 1 2 10 50:", [round(float(miss(np.roll(b[4], j, 0))), 2) for j in (-50, -10, -2, -1, 1, 2, 10, 50)]); lx = np.lexsort((b[4][:, 0].round(4), b[4][:, 1].round(4), b[4][:, 2])); print("same places, row by row:", round(float(miss(b[4][lx])), 2)); np.save(W + "/remeshed.npy", b[4])
    m = bmesh.new(); bmesh.ops.create_icosphere(m, subdivisions=4, radius=1); V = np.array([v.co[:] for v in m.verts]); V = V * (1 + .25 * np.sin(3 * V[:, :1] + 1) * np.cos(4 * V[:, 1:2]) + .15 * np.sin(5 * V[:, 2:])); m.verts.index_update(); np.save(W + "/lumpy.npy", remesh(V, [[v.index for v in f.verts] for f in m.faces], "SHARP", 6, .9))
