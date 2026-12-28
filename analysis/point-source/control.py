"""Objects of ours with known steps.   old.sh OLD WORK control.py   -> control.npz: the 16-fold face corners after Remesh 5 and Subdivision Surface 2, for each"""
import bpy, bmesh, numpy as np
C = bpy.context; D = bpy.data; X = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; out = {}
for o in list(D.objects): D.objects.remove(o, True)
def mod(o, t, **k):
    s = o.modifiers.new("m", t); [setattr(s, a, x) for a, x in k.items()]; bpy.ops.object.modifier_apply(modifier="m")
for nm, seed, th, times, mode in (("a", 7, .5, 1, "SMOOTH"), ("b", 3, .7, 2, "SMOOTH"), ("c", 3, .7, 2, "SHARP"), ("d", 3, .7, 2, "BLOCKS")):
    bpy.ops.mesh.primitive_cube_add(); o = C.object; mod(o, "SUBSURF", levels=3); bpy.ops.object.mode_set(mode="EDIT"); C.tool_settings.mesh_select_mode = (True, False, False); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.mesh.select_random(percent=50, seed=seed); bpy.ops.mesh.delete(type="VERT"); bpy.ops.object.mode_set(mode="OBJECT")
    for _ in range(times): mod(o, "SOLIDIFY", thickness=th)
    v = np.array([x.co for x in o.data.vertices]); lo, hi = v.min(0), v.max(0); mod(o, "REMESH", mode=mode, octree_depth=5); n = len(o.data.polygons); mod(o, "SUBSURF", levels=2); v = np.array([x.co for x in o.data.vertices]); f = np.array([p.vertices for p in o.data.polygons]); out[nm] = v[f]; out[nm + "box"] = np.array([lo, hi]); print("RESULT", nm, "Remesh faces", n, "after subdivision", len(f), flush=True); D.objects.remove(o, True)
np.savez_compressed("/w/control.npz", **out)
