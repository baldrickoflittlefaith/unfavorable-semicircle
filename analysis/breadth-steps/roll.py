"""C9: the added cube with every face's corner list started later, and its three subdivisions, in 2.79b.   old.sh OLD WORK roll.py   Leaves roll.npz"""
import bpy, numpy as np
C = bpy.context; bpy.ops.mesh.primitive_cube_add(); me = C.object.data; V = [tuple(v.co) for v in me.vertices]; F = [tuple(p.vertices) for p in me.polygons]; print("RESULT", V, F); out = {}
for r in range(4):
    m = bpy.data.meshes.new("r"); m.from_pydata(V, [], [f[r:] + f[:r] for f in F]); m.update(calc_edges=True); o = bpy.data.objects.new("r", m); C.scene.objects.link(o); s = o.modifiers.new("s", "SUBSURF"); s.levels = 3; C.scene.update(); q = o.to_mesh(C.scene, True, "PREVIEW")
    out["v%d" % r] = np.array([v.co for v in q.vertices]); out["e%d" % r] = np.array([e.vertices for e in q.edges]); print("RESULT", r, [tuple(e.vertices) for e in m.edges])
np.savez_compressed("/w/roll.npz", **out)
