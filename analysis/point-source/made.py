"""H2: objects of ours for the comparison.   old.sh OLD WORK made.py   -> made.npz: settings, number of faces, packed full / empty states of the 33^3 grid corners"""
import bpy, bmesh, sys, numpy as np
C = bpy.context; D = bpy.data; X = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; LI = (["1320", "3762", "7546", "5104", "0264", "5731"], ["0132", "2376", "6754", "4510", "2640", "7315"])
for o in list(D.objects): D.objects.remove(o, True)
def run(me, mods):
    o = D.objects.new("t", me); C.scene.objects.link(o)
    for t, k in mods:
        m = o.modifiers.new("m", t)
        for a, x in k.items(): setattr(m, a, x)
    e = o.to_mesh(C.scene, True, "PREVIEW"); D.objects.remove(o, True); return e
def state(me):
    """Remesh in Blocks: every face middle is the middle of a grid edge -> full / empty by counting along the first axis"""
    v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3); lo, hi = v.min(0), v.max(0); r = run(me, [("REMESH", dict(mode="BLOCKS", octree_depth=5, scale=.9, use_remove_disconnected=False))]); n = len(r.polygons); q = np.empty(n * 3); r.polygons.foreach_get("center", q); D.meshes.remove(r); q = (q.reshape(-1, 3) - (lo + hi) / 2) / ((hi - lo).max() / .9 / 32) + 16
    a = q[np.abs(q[:, 0] - np.floor(q[:, 0]) - .5) < .1]; g = np.zeros((34, 33, 33), np.uint8); i = np.round(a - [.5, 0, 0]).astype(int); k = ((i >= 0) & (i <= 32)).all(1); g[tuple((i[k] + [1, 0, 0]).T)] ^= 1; return n, (np.cumsum(g, 0) % 2)[:33]
def base(l, lv, th):
    b = bmesh.new(); v = [b.verts.new(p) for p in X]; [b.faces.new([v[int(c)] for c in f]) for f in LI[l]]; b.normal_update(); m = D.meshes.new("c"); b.to_mesh(m); full = run(m, [("SUBSURF", dict(levels=lv))])
    if th < 0: return full
    if th < 10:
        b = bmesh.new(); b.from_mesh(full); ax, s = th // 2, 1 - 2 * (th % 2); bmesh.ops.delete(b, geom=[f for f in b.faces if f.calc_center_median()[ax] * s > 0], context=5); b.to_mesh(full); return full
    o = D.objects.new("o", full); C.scene.objects.link(o); C.scene.objects.active = o; o.select = True; bpy.ops.object.mode_set(mode="EDIT"); C.tool_settings.mesh_select_mode = (True, False, False); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.mesh.select_random(percent=50, seed=th - 10); bpy.ops.mesh.delete(type="VERT"); bpy.ops.object.mode_set(mode="OBJECT"); D.objects.remove(o, True); return full
if __name__ == "__main__":
    row, bits = [], []
    for l in (0, 1):
        for lv in (2, 3, 4):
            for th in [-1] + list(range(6)) + list(range(10, 20)):
                b0 = base(l, lv, th)
                for t in (.1, .2, .35, .5, .7, .9, 1.1, 1.41, 1.7, 2., 2.5, 3.):
                    e = b0
                    for k in range(1, 5):
                        e = run(e, [("SOLIDIFY", dict(thickness=t))])
                        if len(e.polygons) > 60000 or not len(e.polygons): break
                        n, g = state(e); row.append((l, lv, th, t, k, n)); bits.append(np.packbits(g.astype(bool).ravel()))
                for m in list(D.meshes):
                    if m.users == 0: D.meshes.remove(m)
            print("RESULT", l, lv, len(row), flush=True); np.savez_compressed("/w/made.npz", row=np.array(row, float), bits=np.array(bits))
