"""OUR OWN lists of triangles of DIAGONAL's size, made in Blender 4.2.23 (marching cubes: written here).   nice BLENDER_PYTHON -B analysis/diagonal-order/make.py WORK
The body is ours: a bent, two-lobed blob with bumps. It is not meant to look like DIAGONAL; only its size and number of triangles are."""
import bpy, bmesh, sys, numpy as np
W = sys.argv[1]; TWO = len(sys.argv) > 2; rng = np.random.default_rng(12 if TWO else 11); N = 14700          # a second word on the command line: the second body, names ending in -b
BEND = 1.1 if TWO else .35; AX = [1.0, .85, .6] if TWO else [1.25, .75, .5]
K = rng.normal(0, 1.6, (40, 3)); PH = rng.uniform(0, 6.28, 40)
def bump(u): return 1 + .06 * np.sin(u @ K.T * 1.7 + PH).sum(1) / 3
def body(v):
    """unit sphere -> blob"""
    u = v / np.linalg.norm(v, axis=1)[:, None]; r = bump(u)[:, None] * (.62 + .55 * u[:, :1] ** 2); p = u * r * AX; p[:, 1] += BEND * np.sin(2.2 * p[:, 0]); return p
def field(p):
    """inside > 0, for marching cubes"""
    q = p.copy(); q[:, 1] -= BEND * np.sin(2.2 * q[:, 0]); q = q / AX; r = np.linalg.norm(q, axis=1) + 1e-9; u = q / r[:, None]; return bump(u) * (.62 + .55 * u[:, 0] ** 2) - r
def clean(): bpy.ops.wm.read_factory_settings(use_empty=True)
def add(bm=None, me=None):
    if bm is not None: me = bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("o", me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active = o; return o
def shape(o): v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", v); o.data.vertices.foreach_set("co", body(v.reshape(-1, 3)).ravel()); o.data.update()
def out(o, tri=True):
    if tri: o.modifiers.new("t", "TRIANGULATE")
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh(); f = np.empty(len(m.polygons) * 3, int); m.polygons.foreach_get("vertices", f); v = np.empty(len(m.vertices) * 3); m.vertices.foreach_get("co", v); return v.reshape(-1, 3)[f.reshape(-1, 3)]
def ico(n): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=n, radius=1); return bm
L = {}
clean(); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=98, v_segments=76, radius=1); o = add(bm); shape(o); L["rings"] = out(o)
clean(); o = add(ico(6)); shape(o); L["ico"] = out(o)
clean(); o = add(ico(6)); shape(o); m = o.modifiers.new("r", "REMESH"); m.mode = "SMOOTH"; m.octree_depth = 7; m.scale = .63; m.use_remove_disconnected = False; L["remesh"] = out(o)
e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = o.modifiers["t"]; o.modifiers.remove(m); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh(); f = np.empty(len(m.polygons) * 4, int); m.polygons.foreach_get("vertices", f); v = np.empty(len(m.vertices) * 3); m.vertices.foreach_get("co", v); L["remesh2"] = v.reshape(-1, 3)[f.reshape(-1, 4)[:, [0, 1, 2, 2, 3, 0]].reshape(-1, 3)]          # every face split in place
clean(); o = add(ico(7)); shape(o); m = o.modifiers.new("d", "DECIMATE"); m.ratio = N / len(o.data.polygons); L["decimate"] = out(o)
clean(); bm = ico(6); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True); o = add(bm); shape(o)
v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); v[:, 2] = np.maximum(v[:, 2], 0); o.data.vertices.foreach_set("co", v.ravel()); m = o.modifiers.new("m", "MIRROR"); m.use_axis = (False, False, True); L["mirror"] = out(o)
clean(); bm = bmesh.new(); t = np.linspace(-1.2, 1.2, 230); vs = [bm.verts.new((.35 + .15 * np.sin(5 * x) + .08 * np.sin(13 * x), 0, x * .6)) for x in t]; [bm.edges.new(q) for q in zip(vs[:-1], vs[1:])]; o = add(bm); m = o.modifiers.new("s", "SCREW"); m.steps = m.render_steps = 32; L["screw"] = out(o)
clean(); mb = bpy.data.metaballs.new("b"); mb.resolution = mb.render_resolution = .04; mb.threshold = .3; o = bpy.data.objects.new("b", mb); bpy.context.scene.collection.objects.link(o)
for x in np.linspace(-1, 1, 7): e = mb.elements.new(); e.co = (x, .35 * np.sin(2.2 * x) + rng.normal(0, .08), rng.normal(0, .08)); e.radius = .62
bpy.context.view_layer.update(); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = bpy.data.meshes.new_from_object(e); clean_o = add(me=me); L["metaball"] = out(clean_o)
# marching cubes: table made here by walking round the box's sides; more than one loop in a box stays apart (inside corners cut off singly on a doubtful side)
C = np.array([[x, y, z] for z in (0, 1) for y in (0, 1) for x in (0, 1)]); ed = [(a, b) for a in range(8) for b in range(a + 1, 8) if np.abs(C[a] - C[b]).sum() == 1]; eid = {e: i for i, e in enumerate(ed)}
sides = []
for ax in range(3):
    for s in (0, 1):
        u, w = [(1, 2), (2, 0), (0, 1)][ax]; q = [next(i for i in range(8) if C[i, ax] == s and C[i, u] == a and C[i, w] == b) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]; sides.append(q if s else q[::-1])
def table(c):
    on = [(c >> i) & 1 for i in range(8)]; nxt = {}
    for q in sides:
        for i in range(4):
            a, b = q[i], q[(i + 1) % 4]                      # going round seen from outside: enter an inside run at a->b, leave at its end
            if not on[a] and on[b]:
                j = (i + 1) % 4
                while on[q[(j + 1) % 4]]: j = (j + 1) % 4
                nxt[eid[tuple(sorted((q[j], q[(j + 1) % 4])))]] = eid[tuple(sorted((a, b)))]
    t = []
    while nxt:
        s = next(iter(nxt)); l = [s]; x = nxt.pop(s)
        while x != s: l.append(x); x = nxt.pop(x)
        t += [(l[0], l[i], l[i + 1]) for i in range(1, len(l) - 1)]
    return t
TAB = [table(c) for c in range(256)]
def marching(n):
    g = np.linspace(-1.75, 1.75, n + 1); X = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1); F = field(X.reshape(-1, 3)).reshape((n + 1,) * 3); idx = sum(((F[C[i, 0]:n + C[i, 0], C[i, 1]:n + C[i, 1], C[i, 2]:n + C[i, 2]] > 0).astype(int) << i) for i in range(8)); o = []
    for z, y, x in np.argwhere(np.moveaxis((idx > 0) & (idx < 255), (0, 1, 2), (2, 1, 0))):          # x fastest, z slowest
        P = []
        for a, b in ed: pa, pb = [tuple(np.array([x, y, z]) + C[k]) for k in (a, b)]; fa, fb = F[pa], F[pb]; w = fa / (fa - fb) if (fa > 0) != (fb > 0) else 0; P.append(X[pa] + w * (X[pb] - X[pa]))
        o += [[P[i] for i in t] for t in TAB[idx[x, y, z]]]
    return np.array(o)
L["cubes"] = marching(92)
sig = np.array([31.6, 29.9, 14.2]); q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
for k, T in L.items():
    n0 = len(T); P = T.reshape(-1, 3); s = np.linalg.norm(sig) / np.sqrt(P.var(0).sum()); w, v = np.linalg.eigh(np.cov(P.T)); g = (P - P.mean(0)) @ v[:, ::-1]; R = np.eye(3) if k == "cubes" else q                 # marching cubes stays along the colour axes, the kindest case
    T = (g @ v[:, ::-1].T @ R * s + [150, 90, 80]).reshape(-1, 3, 3); e = np.linalg.norm(T[:, 0] - T[:, 1], axis=1); print(f"{k}: {n0} triangles, middle edge {np.median(e):.2f} levels, scale {s:.1f} levels a unit" + (f", box {s*3.5/92:.2f} levels" if k == "cubes" else ""), "range", T.min((0, 1)).round(), T.max((0, 1)).round(), flush=True); np.save(f"{W}/made-{k}" + ("-b" if TWO else "") + ".npy", T)
