"""C12: Solidify on the start mesh found in BREADTH.   old.sh OLD WORK solidify.py   (WORK: old_cube.npz, start.npz)"""
import bpy, numpy as np, sys
C = bpy.context; z = np.load("/w/old_cube.npz"); ok = np.load("/w/start.npz")["ok"]; X = [(x, y, zz) for x in (-1, 1) for y in (-1, 1) for zz in (-1, 1)]; import bmesh
def start(unit):
    b = bmesh.new(); v = [b.verts.new(p) for p in X]; [b.faces.new([v[int(c)] for c in f]) for f in ["1320", "3762", "7546", "5104", "0264", "5731"]]; m = bpy.data.meshes.new("c"); b.to_mesh(m); o = bpy.data.objects.new("c", m); C.scene.objects.link(o); s = o.modifiers.new("s", "SUBSURF"); s.levels = 3; C.scene.update(); q = o.to_mesh(C.scene, True, "PREVIEW")
    b = bmesh.new(); b.from_mesh(q); b.verts.ensure_lookup_table()
    if unit:
        for w in b.verts: w.co.normalize()
    bmesh.ops.delete(b, geom=[w for w in b.verts if not ok[w.index]], context=1); r = bpy.data.meshes.new("start"); b.to_mesh(r); return r
me = start(True); idx = np.flatnonzero(ok); E = np.array([e.vertices for e in me.edges]); deg = np.bincount(E.ravel(), minlength=len(idx)); print("RESULT start mesh", len(me.vertices), "corners", len(E), "edges", len(me.polygons), "faces", (deg == 0).sum(), "isolated"); np.savez("/w/mesh.npz", v=np.array([v.co for v in me.vertices]), e=E, idx=idx, f=np.array([p.vertices for p in me.polygons]))
inface = np.zeros(len(idx), bool); [inface.__setitem__(i, True) for p in me.polygons for i in p.vertices]
for t in (.5, 1., 2., 6.):
    for off in (-1., 0., 1.):
        for even in (False, True):
            for rim in (True, False):
                o = bpy.data.objects.new("o", me); C.scene.objects.link(o); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = t; s.offset = off; s.use_even_offset = even; s.use_rim = rim; C.scene.update(); q = o.to_mesh(C.scene, True, "PREVIEW"); v = np.array([x.co for x in q.vertices]); r = np.linalg.norm(v, axis=1); n = len(idx); ee = np.array([x.vertices for x in q.edges]); k = (ee >= n).sum(1); w = np.flatnonzero(np.diff(k)); g = lambda a: "%.3f-%.3f" % (a.min(), a.max()) if len(a) else "-"
                print("RESULT t %.1f offset %2d even %d rim %d: corners %d edges %d;" % (t, off, even, rim, len(v), len(ee)), "copy 1", g(r[:n]), "; copy 2: isolated", g(r[n:2 * n][deg == 0]), "on faces", g(r[n:2 * n][inface]), "on edges only", g(r[n:2 * n][(deg > 0) & ~inface]), "; kinds of edges in order", [(int(k[i]), int(c)) for i, c in zip(np.r_[0, w + 1], np.diff(np.r_[0, w + 1, len(k)]))][:6]); bpy.data.objects.remove(o, True)
