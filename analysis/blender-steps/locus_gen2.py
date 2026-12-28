"""L2: as locus_gen.py, Solidify 1 to 4 times between the two Remeshes.   old.sh OLD WORK locus_gen2.py   -> l2-*.npz (corners in boxes of the last grid)"""
import bpy, bmesh, numpy as np
C = bpy.context; D = bpy.data
for o in list(D.objects): D.objects.remove(o, True)
def app(o, t, **k):
    m = o.modifiers.new("m", t)
    for a, x in k.items(): setattr(m, a, x)
    C.scene.objects.active = o; bpy.ops.object.modifier_apply(modifier="m")
def cut(o, sd): C.scene.objects.active = o; bpy.ops.object.mode_set(mode="EDIT"); C.tool_settings.mesh_select_mode = (True, False, False); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.mesh.select_random(percent=50, seed=sd); bpy.ops.mesh.delete(type="VERT"); bpy.ops.object.mode_set(mode="OBJECT")
def out(o, nm, B):
    v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); lo, hi = v.min(0), v.max(0); s = (hi - lo).max() / .9; c = (lo + hi) / 2 - s / 2
    app(o, "REMESH", mode=B, octree_depth=7, scale=.9, use_remove_disconnected=False); n = len(o.data.polygons); v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", v); q = np.empty(n * 4, int); o.data.polygons.foreach_get("vertices", q) if False else o.data.loops.foreach_get("vertex_index", q); np.savez_compressed("/w/l2-" + nm + ".npz", P=((v.reshape(-1, 3)[q.reshape(-1, 4)] - c) / s * 128).astype(np.float32)); print("RESULT", nm, n, flush=True)
bpy.ops.mesh.primitive_cube_add(); b = C.object; app(b, "SUBSURF", levels=3); cut(b, 1); app(b, "SOLIDIFY", thickness=.5); app(b, "SOLIDIFY", thickness=.35); v = np.array([x.co for x in b.data.vertices]); cube = np.ptp(v, 0).max() / .9 / 32; app(b, "REMESH", mode="BLOCKS", octree_depth=5, scale=.9, use_remove_disconnected=False)
for t in (.15, .2, .25, .3, .35, .4, .45, .5):
    for of in (-1, 0, 1):
        a = b.copy(); a.data = b.data.copy(); C.scene.objects.link(a)
        for k in range(1, 5):
            app(a, "SOLIDIFY", thickness=t * cube, offset=of)
            if len(a.data.polygons) > 400000: break
            o = a.copy(); o.data = a.data.copy(); C.scene.objects.link(o); out(o, "%d-%g_%d" % (k, t, of), "SMOOTH"); D.objects.remove(o, True)
        D.objects.remove(a, True)
