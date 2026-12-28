"""Sources for the ball: cubes, halved or thinned out at random, thickened, Remesh depth 5.   old.sh OLD WORK ball_gen.py   -> ball_rows.npy (settings, number, nine stretches)"""
import bpy, bmesh, numpy as np
C = bpy.context; D = bpy.data
for o in list(D.objects): D.objects.remove(o, True)
def bases():
    for lv in (2, 3, 4):
        bpy.ops.mesh.primitive_cube_add(); o = C.object; s = o.modifiers.new("s", "SUBSURF"); s.levels = lv; bpy.ops.object.modifier_apply(modifier="s"); full = o.data.copy(); yield lv, -1, full
        h = full.copy(); b = bmesh.new(); b.from_mesh(h); bmesh.ops.delete(b, geom=[x for x in b.faces if x.calc_center_median().z > 0], context=5); b.to_mesh(h); b.free(); yield lv, -2, h
        for sd in range(9):
            o.data = full.copy(); bpy.ops.object.mode_set(mode="EDIT"); C.tool_settings.mesh_select_mode = (True, False, False); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.mesh.select_random(percent=50, seed=sd); bpy.ops.mesh.delete(type="VERT"); bpy.ops.object.mode_set(mode="OBJECT"); yield lv, sd, o.data.copy()
        D.objects.remove(o, True)
def run(me, mods):
    o = D.objects.new("t", me); C.scene.objects.link(o)
    for t, k in mods:
        m = o.modifiers.new("m", t)
        for a, x in k.items(): setattr(m, a, x)
    e = o.to_mesh(C.scene, True, "PREVIEW"); D.objects.remove(o, True); return e
rows = []
for lv, sd, me in list(bases()):
    for t in np.arange(.1, 5.01, .1):
        e = me
        for k in range(1, 6):
            e2 = run(e, [("SOLIDIFY", dict(thickness=float(t)))]); e = e2
            if len(e.polygons) > 60000 or len(e.polygons) == 0: break
            v = np.empty(len(e.vertices) * 3); e.vertices.foreach_get("co", v); v = v.reshape(-1, 3); lo, hi = v.min(0), v.max(0); c = (lo + hi) / 2; ext = (hi - lo).max()
            for sc in (.9, .99):
                for dis in (False, True):
                    r = run(e, [("REMESH", dict(mode="BLOCKS", octree_depth=5, scale=sc, use_remove_disconnected=dis))]); n = len(r.polygons)
                    if not n: rows.append([lv, sd, t, k, sc, dis] + [0] * 10); D.meshes.remove(r); continue
                    q = np.empty(n * 3); r.polygons.foreach_get("center", q); q = (q.reshape(-1, 3) - c) / (ext / sc / 32); cut = (np.abs(q) < .02).any(1); b = (q[:, 0] > 0) * 4 + (q[:, 1] > 0) * 2 + (q[:, 2] > 0); rows.append([lv, sd, t, k, sc, dis, n] + [int(((b == i) & ~cut).sum()) for i in range(8)] + [int(cut.sum())]); D.meshes.remove(r)
    print("RESULT", lv, sd, len(rows), flush=True)
np.save("/w/ball_rows.npy", np.array(rows, float))
