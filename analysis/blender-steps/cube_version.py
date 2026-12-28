"""V1: the cube of 2.74 to 2.77a and that of 2.78 on, six halves each, thickened four times.   old.sh OLD WORK cube_version.py   -> cubes.npz"""
import bpy, bmesh, numpy as np
C = bpy.context; D = bpy.data; X = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; LST = {"2.77": "1320 3762 7546 5104 0264 5731", "2.78": "0132 2376 6754 4510 2640 7315"}
def app(o, t, **k):
    m = o.modifiers.new("m", t)
    for a, x in k.items(): setattr(m, a, x)
    C.scene.objects.active = o; bpy.ops.object.modifier_apply(modifier="m")
def quads(o): v = np.array([x.co for x in o.data.vertices]); return v[np.array([list(p.vertices) for p in o.data.polygons])]
def typed(s):
    b = bmesh.new(); v = [b.verts.new(p) for p in X]; [b.faces.new([v[int(c)] for c in f]) for f in s.split()]; b.normal_update(); m = D.meshes.new("c"); b.to_mesh(m); o = D.objects.new("c", m); C.scene.objects.link(o); C.scene.objects.active = o; app(o, "SUBSURF", levels=3); return o
bpy.ops.mesh.primitive_cube_add(); a = C.object; app(a, "SUBSURF", levels=3); A = quads(a); out = {}
for nm, s in LST.items():
    o = typed(s); Q = quads(o); print("RESULT", nm, "equals 2.79b's own added cube:", Q.shape == A.shape and bool(np.abs(Q - A).max() < 1e-5))
    for ax in range(3):
        for sg in (-1, 1):
            h = o.copy(); h.data = o.data.copy(); C.scene.objects.link(h); b = bmesh.new(); b.from_mesh(h.data); bmesh.ops.delete(b, geom=[f for f in b.faces if f.calc_center_median()[ax] * sg < 0], context=5); b.to_mesh(h.data); b.free()
            for k in range(4): app(h, "SOLIDIFY", thickness=1.41, offset=-1)
            q = quads(h); out["%s|%s%s" % (nm, "xyz"[ax], "+" if sg > 0 else "-")] = q; print("RESULT", nm, "xyz"[ax], sg, len(q))
np.savez("/w/cubes.npz", **out)
