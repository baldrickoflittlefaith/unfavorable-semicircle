"""All lists of CHECKS.txt, by Blender 2.78c.  sh bl.sh gen.py PART PARTS  -> w/lists-PART.npz-like files (pickled numpy arrays)"""
import bpy, sys, numpy as np, hashlib, time, itertools, json
from mathutils import Vector
part, parts = [int(x) for x in sys.argv[sys.argv.index("--") + 1:][:2]]
O = bpy.ops; M = O.mesh; ctx = bpy.context; ctx.user_preferences.edit.use_global_undo = False; ctx.user_preferences.edit.undo_steps = 0
for ob in list(bpy.data.objects): bpy.data.objects.remove(ob, True)
START = {"plane": lambda: M.primitive_plane_add(), "cube": lambda: M.primitive_cube_add(), "circle32 face": lambda: M.primitive_circle_add(vertices=32, fill_type="NGON"), "circle32 fan": lambda: M.primitive_circle_add(vertices=32, fill_type="TRIFAN")}
for n in range(2, 10): START["grid %d" % n] = lambda n=n: M.primitive_grid_add(x_subdivisions=n + 1, y_subdivisions=n + 1)
for n in (32, 16, 8): START["cylinder %d" % n] = lambda n=n: M.primitive_cylinder_add(vertices=n)
START["cone 32"] = lambda: M.primitive_cone_add()
START["torus 48x12"] = lambda: M.primitive_torus_add(); START["torus 32x8"] = lambda: M.primitive_torus_add(major_segments=32, minor_segments=8)
for a, b in ((32, 16), (16, 8), (8, 6)): START["uv %dx%d" % (a, b)] = lambda a=a, b=b: M.primitive_uv_sphere_add(segments=a, ring_count=b)
for k in (1, 2): START["ico %d" % k] = lambda k=k: M.primitive_ico_sphere_add(subdivisions=k)
START["monkey"] = lambda: M.primitive_monkey_add()
CAP = 6000
def mod(kind, **kw):
    def f(me):
        ob = bpy.data.objects.new("t", me); ctx.scene.objects.link(ob); m = ob.modifiers.new("m", kind)
        for k, v in kw.items(): setattr(m, k, v)
        r = ob.to_mesh(ctx.scene, True, "PREVIEW"); bpy.data.objects.remove(ob, True); return r
    return f
import resource, bmesh
def rebuild(me, keep):
    r = bpy.data.meshes.new("h"); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[f for f, k in zip(bm.faces[:], keep) if not k], context=5); bm.to_mesh(r); bm.free(); return r
def half(ax, s):
    def f(me): c = np.array([p.center[ax] for p in me.polygons]) * s; return rebuild(me, c > 1e-5) if len(c) else None
    return f
import bmesh
def edit(op):
    def f(me): r = bpy.data.meshes.new("e"); bm = bmesh.new(); bm.from_mesh(me); op(bm); bm.normal_update(); bm.to_mesh(r); bm.free(); return r
    return f
def pull(bm):
    bm.normal_update(); g = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:] + bm.edges[:] + bm.verts[:])["geom"]; bm.normal_update(); vs = [v for v in g if isinstance(v, bmesh.types.BMVert)]; to = [v.co + v.normal * .5 for v in vs]
    for v, p in zip(vs, to): v.co = p
STEP = {}
for k in range(1, 6): STEP["sub%d" % k] = mod("SUBSURF", levels=k)
for k in (1, 2): STEP["simple%d" % k] = mod("SUBSURF", levels=k, subdivision_type="SIMPLE")
for a, n in enumerate("xyz"):
    for s in (-1, 1): STEP["half %s%s" % (n, "+" if s > 0 else "-")] = half(a, s)
for t in (.2, .5, 1., 1.41): STEP["solid %.2f" % t] = mod("SOLIDIFY", thickness=t, offset=-1.)
STEP["mirror"] = mod("MIRROR"); STEP["array"] = mod("ARRAY", count=2)
for m in ("BLOCKS", "SMOOTH", "SHARP"):
    for d in (2, 3, 4, 5): STEP["remesh %s %d" % (m.lower(), d)] = mod("REMESH", mode=m, octree_depth=d, scale=.9)
STEP["wire"] = mod("WIREFRAME", thickness=.2); STEP["bevel"] = mod("BEVEL", width=.2); STEP["cast"] = mod("CAST", factor=1.); STEP["screw"] = mod("SCREW", steps=16, render_steps=16)
STEP["extrude"] = edit(pull); STEP["inset"] = edit(lambda bm: bmesh.ops.inset_region(bm, faces=bm.faces[:], thickness=.2, use_boundary=True, use_even_offset=True))
assert len(START) == 24 and len(STEP) == 37, (len(START), len(STEP))
S3 = ["sub1", "sub2", "sub3"] + ["half " + a + s for a in "xyz" for s in "-+"] + ["solid 0.20", "solid 1.41", "extrude", "inset", "mirror"]; B3 = ["plane", "cube", "circle32 face", "grid 9", "cylinder 32", "uv 32x16"]
seen = set(); stat = dict(series=0, empty=0, big=0, repeat=0, kept=0, failed=0); buf = []; nf = 0; t0 = time.time()
def flush():
    global buf, nf
    if not buf: return
    np.savez("/w/lists-%d-%d.npz" % (part, nf), names=np.array([b[0] for b in buf]), n=np.array([len(b[1]) for b in buf]), mid=np.concatenate([b[1] for b in buf]), quad=np.concatenate([b[2] for b in buf])); buf = []; nf += 1
def record(name, me):
    stat["series"] += 1
    if me == "big": stat["big"] += 1; return
    n = len(me.polygons) if me else 0
    if n == 0: stat["empty"] += 1; return
    if n > CAP: stat["big"] += 1; return
    V = np.empty(len(me.vertices) * 3, "f"); me.vertices.foreach_get("co", V); V = V.reshape(-1, 3); L = np.empty(len(me.loops), "i"); me.loops.foreach_get("vertex_index", L); a = np.empty(n, "i"); t = np.empty(n, "i"); me.polygons.foreach_get("loop_start", a); me.polygons.foreach_get("loop_total", t)
    P = V[L]; c = np.stack([np.add.reduceat(P[:, k].astype("d"), a) for k in range(3)], 1) / t[:, None]
    q = np.full((min(n, 1000), 4, 3), np.nan, "f"); i = np.flatnonzero(t[:1000] == 4); q[i] = P[a[i][:, None] + np.arange(4)]
    h = hashlib.md5(np.round(c, 4).astype("f").tobytes() + np.round(np.nan_to_num(q), 4).tobytes()).digest()
    if h in seen: stat["repeat"] += 1; return
    seen.add(h); stat["kept"] += 1; buf.append((name, c.astype("f"), q))
    if sum(len(b[1]) for b in buf) > 1500000: flush()
def do(name, me):
    if me is None: return None
    if me == "big": return "big"
    n = len(me.polygons); c = len(me.loops)
    if n == 0 and name != "screw": return None
    k = int(name[-1]) if name[:3] in ("sub", "sim") else 0; est = c * 4 ** (k - 1) if k else len(me.edges) * 16 if name == "screw" else n / 2 if name[:4] == "half" else n
    if est > 26000: return "big"                       # not built: too many faces already
    try: r = STEP[name](me)
    except Exception as e: stat["failed"] += 1; print("FAILED", name, e); return None
    return r
def drop(me):
    if me is not None and me != "big" and me.users == 0: bpy.data.meshes.remove(me)
for i, s in enumerate(sorted(START)):
    if i % parts != part: continue
    START[s](); ob = ctx.object; ob.location = (0, 0, 0); me0 = ob.data.copy(); bpy.data.objects.remove(ob, True); record(s, me0)
    for a in sorted(STEP):
        m1 = do(a, me0); record(s + " > " + a, m1)
        for b in sorted(STEP):
            m2 = do(b, m1); record(s + " > " + a + " > " + b, m2)
            if s in B3 and a in S3 and b in S3:
                for c in S3: m3 = do(c, m2); record(s + " > " + a + " > " + b + " > " + c, m3); drop(m3)
            drop(m2)
        drop(m1)
    print("GEN", s, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024, "MB", stat, round(time.time() - t0), flush=True)
flush(); json.dump(stat, open("/w/stat-%d.json" % part, "w"))
