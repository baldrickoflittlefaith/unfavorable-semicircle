"""Random recipes for boxes in Blender 2.79b, places of deleted faces kept. sh old.sh OLD WORK search3.py -> WORK/search3.json"""
import sys, json, time, random; sys.path.insert(0, "/s"); import bpy, bmesh; from sleeve_start import test; import ops; from collections import Counter
LIM = float(open("/w/limit.txt").read()); random.seed(1); R = random; T = json.load(open("/w/targets.json"))
def name(F): r = {}; return [[r.setdefault(x, len(r)) for x in f] for f in F]
def flip(F): return [[f[0]] + f[:0:-1] for f in F]
W = {}
for k in T: W[str(name(T[k]))] = k; W[str(name(flip(T[k])))] = k
ME = {}
for n in ("square", "cube", "square quarters (modifier)", "square quarters (tool)", "grid 3x3"):
    ops.clear()
    if n == "cube": ops.O.primitive_cube_add()
    elif n == "grid 3x3": ops.O.primitive_grid_add(x_subdivisions=3, y_subdivisions=3)
    else: ops.O.primitive_plane_add()
    if "modifier" in n: ops.apply("SUBSURF", levels=1)
    if "tool" in n: ops.edit(); ops.O.select_all(action="SELECT"); ops.O.subdivide(number_cuts=1); ops.leave()
    ME[n] = bmesh.new(); ME[n].from_mesh(bpy.context.object.data)
tmp = bpy.data.meshes.new("tmp")
def lst(b): b.verts.index_update(); return [[v.index for v in f.verts] for f in b.faces]
def edg(b): b.verts.index_update(); return [[v.index for v in e.verts] for e in b.edges]
def save(b): b.to_mesh(tmp); b.free(); c = bmesh.new(); c.from_mesh(tmp); return c
def ring(e):
    Q = [e]; seen = {e}
    for l0 in list(e.link_loops):
        l = l0
        while l and len(l.face.verts) == 4:
            o = l.link_loop_next.link_loop_next
            if o.edge in seen: break
            seen.add(o.edge); Q.append(o.edge); n = [x for x in o.edge.link_loops if x.face != o.face]; l = n[0] if len(n) == 1 else None
    return Q
def ext(b, fs): bmesh.ops.extrude_face_region(b, geom=fs + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts}))
def step(b, k):
    F = b.faces[:]; E = [e for e in b.edges if e.is_boundary]
    if k == "all": ext(b, F); return b, "all extruded"
    if k == "face": i = R.randrange(len(F)); ext(b, [F[i]]); return b, "face %d extruded" % i
    if k == "edge" and E: i = R.randrange(len(E)); e = E[i]; bmesh.ops.extrude_edge_only(b, edges=[e]); return b, "open edge %d extruded" % i
    if k == "cut": A = b.edges[:]; i = R.randrange(len(A)); bmesh.ops.subdivide_edges(b, edges=ring(A[i]), cuts=1, quad_corner_type=1, use_only_quads=True, use_grid_fill=True); return b, "cut across edge %d" % i
    if k == "delete" and len(F) > 1: i = R.randrange(len(F)); bmesh.ops.delete(b, geom=[F[i]], context=5); return b, "face %d deleted" % i
    if k == "turn": bmesh.ops.reverse_faces(b, faces=F); return b, "normals turned"
    if k == "save": return save(b), "saved"
    if k == "mirror" and E and len(F) <= 5:
        ch = [R.choice(E)]
        for _ in range(R.randrange(4)):
            n = [e for e in E if e not in ch and any(set(e.verts) & set(c.verts) for c in ch)]
            if n: ch.append(R.choice(n))
        b.verts.index_update(); on = {v.index for e in ch for v in e.verts}; p = [v.index for v in b.verts]; ed = edg(b); F0 = lst(b); b.free(); c = bmesh.new(); V = [c.verts.new() for _ in p]; m = {i: V[i] if i in on else c.verts.new() for i in p}
        for x, y in ed: c.edges.new((V[x], V[y]))
        for x, y in ed:
            if not (x in on and y in on) or not c.edges.get((m[x], m[y])): c.edges.new((m[x], m[y]))
        for f in F0: c.faces.new([V[x] for x in f])
        for f in F0: c.faces.new([m[x] for x in [f[0]] + f[:0:-1]])
        return c, "mirrored at %d open edges" % len(ch)
    return b, None
t0 = time.time(); n = box = 0; hit = Counter(); ex = {}; known = Counter(); kex = {}
KS = ["all", "face", "face", "face", "edge", "cut", "delete", "delete", "turn", "save", "save", "mirror"]
while time.time() - t0 < LIM:
    n += 1; s = R.choice(list(ME)); b = ME[s].copy(); q = [s]
    if s not in ("square",) and (s != "cube" or R.random() < .5):
        k = R.sample(range(len(b.faces)), R.choice((1, 1, 2))); fs = b.faces[:]; bmesh.ops.delete(b, geom=[f for i, f in enumerate(fs) if i not in k], context=5); q.append("only %s kept" % sorted(k))
        if R.random() < .4: b = save(b); q.append("saved")
    for _ in range(R.randrange(1, 6)):
        try: b, w = step(b, R.choice(KS))
        except Exception: w = "x"; break
        if w: q.append(w)
        if not 0 < len(b.faces) <= 10: break
        L = len(b.faces)
        if L in (8, 10):
            F = lst(b)
            if any(len(f) != 4 for f in F): continue
            box += 1; k = W.get(str(name(F)))
            if k: known[k] += 1; kex.setdefault(k, []).append(" > ".join(q))
            try: h = test(F)
            except Exception: h = []
            if h: r = " > ".join(q); hit[r] += 1; ex.setdefault(r, []).append(dict(F=F, E=edg(b), V=len(b.verts), h=h))
    b.free()
print("recipes", n, "lists of 8 or 10 four-cornered faces", box, "| lists of the rod and the open box met", dict(known)); [print("   ", k, "|", x) for k in kex for x in sorted(set(kex[k]), key=len)[:4]]
print("halves in the sleeve's order:", sum(hit.values()), "by", len(hit), "recipes")
for r in sorted(hit, key=lambda r: (r.count(">"), len(r)))[:25]: print("   ", hit[r], r, "| floor and far side", ex[r][0]["h"])
json.dump(ex, open("/w/search3.json", "w"))
