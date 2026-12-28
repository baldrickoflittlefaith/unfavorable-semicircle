"""POINT's library, and the editor's Spin. Runs in Blender 2.79b: sh old.sh OLD WORK primitives.py"""
import bpy, bmesh, math, numpy as np
C = bpy.context; out = {}
def mesh(make):
    b = bmesh.new(); make(b); m = bpy.data.meshes.new("m"); b.to_mesh(m); return m
def mod(me, *ms):
    o = bpy.data.objects.new("o", me); C.scene.objects.link(o)
    for t, k in ms:
        m = o.modifiers.new("m", t)
        for a, v in k.items(): setattr(m, a, v)
    C.scene.update(); r = o.to_mesh(C.scene, True, "PREVIEW"); C.scene.objects.unlink(o); return r
def save(nm, me):
    if len(me.polygons) > 70000 or len(me.vertices) < 8: return
    out[nm + "|V"] = np.array([v.co[:] for v in me.vertices], np.float32); out[nm + "|F"] = np.array([tuple(p.vertices) + (-1,) * (4 - len(p.vertices)) for p in me.polygons if len(p.vertices) <= 4], np.int32).reshape(-1, 4)
def half(me, ax, sg):
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co[ax] * sg < -1e-5], context=1); m = bpy.data.meshes.new("h"); b.to_mesh(m); return m
S = {}; ops = bmesh.ops
S["cube"] = mesh(lambda b: ops.create_cube(b, size=2.)); S["square"] = mesh(lambda b: ops.create_grid(b, x_segments=2, y_segments=2, size=1.))
for n in (10, 32, 64, 76, 77, 100): S["grid %d" % n] = mesh(lambda b: ops.create_grid(b, x_segments=n, y_segments=n, size=1.))
for s, r in ((8, 8), (16, 8), (16, 16), (32, 16), (24, 24), (48, 24), (32, 32), (64, 32), (64, 64), (100, 50), (96, 48), (128, 64), (100, 100), (128, 128)): S["UV sphere %d x %d" % (s, r)] = mesh(lambda b: ops.create_uvsphere(b, u_segments=s, v_segments=r, diameter=1.))
for n in range(1, 8): S["icosphere %d" % n] = mesh(lambda b: ops.create_icosphere(b, subdivisions=n, diameter=1.))
for s in (16, 32): S["cylinder %d" % s] = mesh(lambda b: ops.create_cone(b, cap_ends=True, cap_tris=True, segments=s, diameter1=1., diameter2=1., depth=2.)); S["cone %d" % s] = mesh(lambda b: ops.create_cone(b, cap_ends=True, cap_tris=True, segments=s, diameter1=1., diameter2=0., depth=2.))
bpy.ops.mesh.primitive_torus_add(); S["torus"] = C.object.data.copy()
for nm, me in sorted(S.items()):
    save(nm, me); n = len(me.polygons)
    for l in range(0, 7):
        if l and (n * 4 ** l > 70000 or (n * 4 ** l < 300)): continue
        q = mod(me, ("SUBSURF", dict(levels=l))) if l else me; t = nm + (", subdivided %d" % l if l else ""); save(t, q)
        if not l or nm in ("cube", "torus") or nm.startswith(("UV sphere 16 x 8", "icosphere 2", "UV sphere 32 x 16")):
            save(t + ", thickened", mod(q, ("SOLIDIFY", dict(thickness=.1))))
            if not nm.startswith(("square", "grid")):
                for ax in range(3):
                    for sg in (1, -1):
                        h = half(q, ax, sg); u = "half %s%s" % ("+-"[sg < 0], "xyz"[ax]); save(t + ", " + u, h)
                        if len(h.polygons) > 30: save(t + ", " + u + ", thickened", mod(h, ("SOLIDIFY", dict(thickness=.2))))
np.savez("library.npz", **out); print("RESULT shapes", len(out) // 2)
b = bmesh.new(); v = [b.verts.new(p) for p in ((1, 0, 0), (2, 0, .5), (0, 1.5, 1), (.3, 1, 2), (-1, -1, 0), (-2, -1, 1))]; e = [b.edges.new((v[i], v[j])) for i, j in ((3, 2), (0, 1), (5, 4))]
ops.spin(b, geom=v + e, cent=(0, 0, 0), axis=(0, 0, 1), dvec=(0, 0, 0), angle=2 * math.pi, space=__import__("mathutils").Matrix.Identity(4), steps=16, use_duplicate=False); b.faces.ensure_lookup_table()
z = [round(sum(sorted(q.co.z for q in f.verts)) / 4, 2) for f in b.faces]; print("RESULT editor's Spin, 3 edges, 16 steps: which edge (by mean height) each of the first 12 faces belongs to:", z[:12], "of", len(z))
