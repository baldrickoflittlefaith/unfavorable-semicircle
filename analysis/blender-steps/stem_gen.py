"""Half of 2.79b's cube x 3, Solidify 0 to 4 times, then Remesh with many settings.   old.sh OLD WORK stem_gen.py   -> gen.npz (H lists), counts printed"""
import bpy, bmesh, numpy as np, itertools
C = bpy.context; D = bpy.data
for o in list(D.objects): D.objects.remove(o, True)
bpy.ops.mesh.primitive_cube_add(); base = C.object; s = base.modifiers.new("s", "SUBSURF"); s.levels = 3; bpy.ops.object.modifier_apply(modifier="s")
def dele(o, f): b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b, geom=[x for x in b.faces if f(x.calc_center_median())], context=5); b.to_mesh(o.data); b.free()
full = base.data.copy(); dele(base, lambda c: c.z > 0); half = base.data.copy()
def run(me, mods):
    o = D.objects.new("t", me); C.scene.objects.link(o)
    for t, k in mods:
        m = o.modifiers.new("m", t)
        for a, x in k.items(): setattr(m, a, x)
    e = o.to_mesh(C.scene, True, "PREVIEW"); D.objects.remove(o, True); return e
def quads(e): n = len(e.polygons); v = np.empty(len(e.vertices) * 3); e.vertices.foreach_get("co", v); v = v.reshape(-1, 3); return np.array([[v[i] for i in p.vertices][:4] for p in e.polygons])
out = {}; tried = 0; rows = []
for nm, me in (("half", half), ("full", full)):
    for k in range(5):
        for t in ([0] if k == 0 else np.arange(1.30, 1.501, .01)):
            e = run(me, [("SOLIDIFY", dict(thickness=float(t)))] * k)
            if k == 4 and nm == "half": out["H%.2f" % t] = quads(e)
            for md, dp, sc, dis in itertools.product(("BLOCKS", "SMOOTH", "SHARP"), (4, 5, 6), (.9, .99), (True, False)):
                if md != "SMOOTH" and round(t * 100) % 5: continue
                r = run(e, [("REMESH", dict(mode=md, octree_depth=dp, scale=sc, use_remove_disconnected=dis))]); tried += 1; rows.append((len(r.polygons), nm, k, round(float(t), 2), md, dp, sc, dis)); D.meshes.remove(r)
            D.meshes.remove(e)
    print("RESULT", nm, tried, flush=True)
np.savez("/w/gen.npz", **out)
for w in (19824, 19984, 9042, 9046):
    print("RESULT wanted", w, "exact", [r for r in rows if r[0] == w][:8], "within 1%:", sum(abs(r[0] - w) < w * .01 for r in rows), sorted(rows, key=lambda r: abs(r[0] - w))[:4])
print("RESULT tried", tried); np.save("/w/rows.npy", np.array([r[0] for r in rows]))
open("/w/rows.txt", "w").write("\n".join(map(str, rows)))
