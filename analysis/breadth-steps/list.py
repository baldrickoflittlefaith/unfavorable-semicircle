"""The edges and corners of Screw X, then Screw Y, on the cube subdivided three times, in Blender's own order. Runs in 2.79b (old.sh OLD WORK list.py) and bpy 4.2. Leaves list-VERSION.npz."""
import bpy, numpy as np
C = bpy.context; old = bpy.app.version < (2, 80, 0)
if old: bpy.ops.mesh.primitive_cube_add(); o = C.object
else:
    for x in list(bpy.data.objects): bpy.data.objects.remove(x)
    bpy.ops.mesh.primitive_cube_add(); o = C.object
def res():
    if old: C.scene.update(); m = o.to_mesh(C.scene, True, "PREVIEW")
    else: C.view_layer.update(); m = bpy.data.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get()))
    v = np.array([x.co for x in m.vertices]); e = np.array([x.vertices for x in m.edges]); print("RESULT", bpy.app.version_string, [q.type for q in o.modifiers], len(v), "corners", len(e), "edges", len(m.polygons), "faces", flush=True); return v, e
m = o.modifiers.new("s", "SUBSURF"); m.levels = 3; v0, e0 = res(); m = o.modifiers.new("x", "SCREW"); m.axis = "X"; v1, e1 = res(); m = o.modifiers.new("y", "SCREW"); m.axis = "Y"; v2, e2 = res()
np.savez_compressed(("/w/" if old else "") + "list-" + ("279" if old else "42") + ".npz", v0=v0, e0=e0, e1=e1, e2=e2, v1=v1, v2=v2)
