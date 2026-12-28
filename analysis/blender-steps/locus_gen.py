"""Chains for LOCUS in 2.79b: crowded start, Remesh depth 5, one step, Remesh depth 7.   old.sh OLD WORK locus_gen.py   -> lg-*.npz (corners in boxes of the last grid)"""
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
    app(o, "REMESH", mode=B, octree_depth=7, scale=.9, use_remove_disconnected=False); n = len(o.data.polygons); v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", v); q = np.empty(n * 4, int); o.data.polygons.foreach_get("vertices", q) if False else o.data.loops.foreach_get("vertex_index", q); np.savez_compressed("/w/lg-" + nm + ".npz", P=((v.reshape(-1, 3)[q.reshape(-1, 4)] - c) / s * 128).astype(np.float32)); print("RESULT", nm, n, flush=True)
for sd in (1, 2, 3):
    bpy.ops.mesh.primitive_cube_add(); b = C.object; app(b, "SUBSURF", levels=3); cut(b, sd); app(b, "SOLIDIFY", thickness=.5); app(b, "SOLIDIFY", thickness=.35)
    for A in ("BLOCKS", "SMOOTH", "SHARP"):
        a = b.copy(); a.data = b.data.copy(); C.scene.objects.link(a); v = np.array([x.co for x in a.data.vertices]); cube = np.ptp(v, 0).max() / .9 / 32; app(a, "REMESH", mode=A, octree_depth=5, scale=.9, use_remove_disconnected=False)
        steps = [("none", None)] + [("solid%g_%g" % (t, of), ("SOLIDIFY", dict(thickness=t * cube, offset=of))) for t in (.1, .25, .5, .75, 1., 1.5) for of in (-1, 0)] + [("wire%g" % t, ("WIREFRAME", dict(thickness=t * cube))) for t in (.1, .25, .5)] + [("cutsolid%g" % t, ("cut", t * cube)) for t in (.1, .25, .5, 1.)]
        if sd > 1 or A != "BLOCKS": steps = [s for s in steps if s[0] in ("none", "solid0.25_0", "solid0.5_0", "solid0.5_-1", "wire0.25", "cutsolid0.25")]
        for nm, st in steps:
            for B in (("SMOOTH", "BLOCKS") if A == "BLOCKS" and sd == 1 else ("SMOOTH",)):
                o = a.copy(); o.data = a.data.copy(); C.scene.objects.link(o)
                if st and st[0] == "cut": cut(o, 1); app(o, "SOLIDIFY", thickness=st[1], offset=0)
                elif st: app(o, st[0], **st[1])
                if len(o.data.polygons): out(o, "%d-%s-%s-%s" % (sd, A, nm, B), B)
                D.objects.remove(o, True)
