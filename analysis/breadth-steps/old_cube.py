"""C10: added cubes of several Blender versions, made corner by corner and face by face, then subdivided three times by 2.79b.   old.sh OLD WORK old_cube.py   Leaves old_cube.npz"""
import bpy, bmesh, numpy as np
C = bpy.context; out = {}; X = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
OLD = [(-1, -1, -1), (-1, 1, -1), (1, 1, -1), (1, -1, -1), (-1, -1, 1), (-1, 1, 1), (1, 1, 1), (1, -1, 1)]     # 2.73 and before: v1 to v8
L = {"2.78": (X, ["0132", "2376", "6754", "4510", "2640", "7315"]), "2.74": (X, ["1320", "3762", "7546", "5104", "0264", "5731"]), "2.69": (OLD, ["4510", "5621", "6732", "7403", "0123", "7654"])}
def sub(me): o = bpy.data.objects.new("r", me); C.scene.objects.link(o); s = o.modifiers.new("s", "SUBSURF"); s.levels = 3; C.scene.update(); q = o.to_mesh(C.scene, True, "PREVIEW"); return np.array([v.co for v in q.vertices]), np.array([e.vertices for e in q.edges])
for k, (V, F) in L.items():
    b = bmesh.new(); v = [b.verts.new(p) for p in V]; [b.faces.new([v[int(c)] for c in f]) for f in F]; m = bpy.data.meshes.new(k); b.to_mesh(m); out[k + "v"], out[k + "e"] = sub(m)
out["startupv"], out["startupe"] = sub(bpy.data.objects["Cube"].data); bpy.ops.mesh.primitive_cube_add(); v, e = sub(C.object.data); print("RESULT control: 2.78's list gives 2.79b's added cube:", np.array_equal(v, out["2.78v"]), np.array_equal(e, out["2.78e"]))
np.savez_compressed("/w/old_cube.npz", **out)
