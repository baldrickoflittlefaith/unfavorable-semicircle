"""C16: Solidify with a clamp on the start mesh, 5 units thick. The first run had the corners on a sphere and 5.8 radii; mesh.npz now holds them as subdivision leaves them.   old.sh OLD WORK clamp.py   (WORK: mesh.npz from solidify.py)   Leaves clamp.npz"""
import bpy, numpy as np
C = bpy.context; z = np.load("/w/mesh.npz"); me = bpy.data.meshes.new("s"); me.from_pydata([tuple(map(float, v)) for v in z["v"]], [tuple(map(int, e)) for e in z["e"]], []); out = {}
import bmesh
b = bmesh.new(); vs = [b.verts.new(tuple(map(float, v))) for v in z["v"]]; [b.edges.new((vs[int(p)], vs[int(q)])) for p, q in z["e"]]; [b.faces.new([vs[int(i)] for i in f]) for f in z["f"]]; me = bpy.data.meshes.new("t"); b.normal_update(); b.to_mesh(me); me.update(calc_edges=False); me.calc_normals(); o = bpy.data.objects.new("o", me); C.scene.objects.link(o); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = 5.
cl = np.r_[0, np.arange(.05, .5001, .01)]
for c in cl:
    s.thickness_clamp = float(c); C.scene.update(); q = o.to_mesh(C.scene, True, "PREVIEW"); v = np.array([x.co for x in q.vertices]); out["v%.2f" % c] = v; out["e"] = np.array([x.vertices for x in q.edges]); r = np.linalg.norm(v[177:], axis=1)
    if round(c * 100) % 5 == 0: print("RESULT clamp %.2f second copies: 5, 50, 95%%: %s; isolated %.2f" % (c, np.percentile(r[r < 4], [5, 50, 95]).round(3) if (r < 4).any() else "-", r.max()), len(v), len(out["e"]))
np.savez_compressed("/w/clamp.npz", **out)
