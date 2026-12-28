"""S16: the half cube's relatives through 2.79b's Remesh, plain and made narrow first and stretched afterwards.   old.sh OLD WORK squeezed.py   -> squeezed.npz"""
import bpy, numpy as np
C = bpy.context; out = {}
def app(o, t, **k):
    m = o.modifiers.new("m", t)
    for a, x in k.items(): setattr(m, a, x)
    C.scene.objects.active = o; bpy.ops.object.modifier_apply(modifier="m")
for nm, f in (("plain", 1.), ("squeezed", .25)):
    bpy.ops.mesh.primitive_cube_add(); o = C.object; app(o, "SUBSURF", levels=3); [app(o, "SOLIDIFY", thickness=t) for t in (.35, .5)]
    for v in o.data.vertices: v.co.y *= f; v.co.z *= f
    app(o, "REMESH", mode="SMOOTH", octree_depth=6 if f == 1 else 7, scale=.9, use_remove_disconnected=False); out[nm] = np.array([p.center for p in o.data.polygons]) / [1, f, f]; print("RESULT", nm, len(out[nm]))
np.savez("/w/squeezed.npz", **out)
