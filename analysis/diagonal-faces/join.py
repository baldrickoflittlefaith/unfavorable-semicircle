"""Join flat neighbors with Limited Dissolve and cut the faces with Triangulate, Blender 2.79b.  Run by blender.sh; reads NAME-body.npz (V, F, points: 1 = points may be dissolved), writes NAME-cut.npz"""
import bpy, bmesh, sys, numpy as np
def curve(P):
    """places of the points on a curve that fills space (Morton order)"""
    q = ((P - P.min(0)) / (P.max(0) - P.min(0)).max() * 1023).astype(int); k = np.zeros(len(P), np.int64)
    for b in range(10):
        for c in range(3): k |= ((q[:, c] >> b) & 1).astype(np.int64) << (3 * b + c)
    return np.argsort(k, kind="mergesort")
def make(V, F): me = bpy.data.meshes.new("c"); me.from_pydata([tuple(map(float, p)) for p in V], [], [tuple(map(int, t)) for t in F]); return me
def join(me, angle, points):
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.dissolve_limit(b, angle_limit=angle, use_dissolve_boundaries=False, verts=b.verts[:] if points else [], edges=b.edges[:], delimit=1); return b
for name in sys.argv[sys.argv.index("--") + 1:]:
    z = np.load(name + "-body.npz"); me = make(z["V"], z["F"]); pts = bool(z["points"]); lo, hi = 0.0, 1.2
    for _ in range(22):
        a = (lo + hi) / 2; b = join(me, a, pts); n = len(b.faces); b.free()
        if n > 2613: lo = a
        else: hi = a
        if abs(n - 2613) <= 2: break
    b = join(me, a, pts)
    if name[0] == "H":                                                          # second test: a compact order of the joined faces
        fs = list(b.faces); o = curve(np.array([list(f.calc_center_median()) for f in fs]))
        for i, j in enumerate(o): fs[j].index = i
        b.faces.sort()
    q = bpy.data.meshes.new("q"); b.to_mesh(q); poly = [list(p.vertices) for p in q.polygons]
    b.free(); b = bmesh.new(); b.from_mesh(q)                                   # the mesh is written and read again, as when Edit Mode is left; without this the free places left by the joined faces are filled first and there are no two passes
    bmesh.ops.triangulate(b, faces=b.faces[:], quad_method=0, ngon_method=0); t = bpy.data.meshes.new("t"); b.to_mesh(t); T = np.array([list(p.vertices) for p in t.polygons]); P = np.array([list(v.co) for v in t.vertices]); L = np.array([len(p) for p in poly])
    np.savez(name + "-cut.npz", T=T, P=P, L=L, C=np.concatenate(poly)); print("RESULT", name, "points dissolved" if pts else "edges only", "| angle %.3f degrees" % np.degrees(a), "| points", len(P), "| faces", len(L), "| triangles", len(T), "| corners, mean %.2f" % L.mean(), np.bincount(L)[3:16].tolist(), "more", int((L > 15).sum()), flush=True)
