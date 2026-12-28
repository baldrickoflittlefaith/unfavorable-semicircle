"""Meshes for comparison, from Blender 2.79b: sh analysis/breadth-model/old.sh OLD WORK shapes.py   (axes and lists as Blender gives them; leaves WORK/shapes.npz)"""
import bpy, bmesh, numpy as np
C = bpy.context; out = {}
def save(nm, me): out[nm + "|v"] = np.array([v.co for v in me.vertices]); out[nm + "|e"] = np.array([e.vertices for e in me.edges]).reshape(-1, 2); out[nm + "|f"] = np.array([tuple(p.vertices) + (-1,) * (4 - len(p.vertices)) for p in me.polygons if len(p.vertices) < 5]).reshape(-1, 4)
def make(nm, op, *mods, **k):
    op(**k); o = C.object
    for t, a in mods:
        m = o.modifiers.new("m", t)
        for x, v in a.items(): setattr(m, x, v)
    C.scene.update(); save(nm, o.to_mesh(C.scene, True, "PREVIEW")); bpy.data.objects.remove(o, True)
P = bpy.ops.mesh
for n in range(6): make("cube%d" % n, P.primitive_cube_add, *([("SUBSURF", dict(levels=n))] if n else []))
for n in range(1, 6): make("cubeSimple%d" % n, P.primitive_cube_add, ("SUBSURF", dict(levels=n, subdivision_type="SIMPLE")))
for n in range(1, 6): make("ico%d" % n, P.primitive_ico_sphere_add, subdivisions=n)
for s in (8, 12, 16, 24, 32):
    for r in (4, 6, 8, 12, 16, 24, 32): make("uv%dx%d" % (s, r), P.primitive_uv_sphere_add, segments=s, ring_count=r)
for n in range(3): make("monkey%d" % n, P.primitive_monkey_add, *([("SUBSURF", dict(levels=n))] if n else []))
np.savez_compressed("/w/shapes.npz", **out); print("RESULT", bpy.app.version_string, {k: len(v) for k, v in out.items() if k[-1] in "ve" and k[0] in "cim"})
