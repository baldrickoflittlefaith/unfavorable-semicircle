"""All short sequences of modelling steps in Blender 2.79b; sets of faces with first corners compared. WORK/targets.json from targets.py. sh old.sh OLD WORK search2.py -> WORK/search2.json"""
import sys, json, time; sys.path.insert(0, "/s"); import bpy, bmesh; from canon import *
import ops
T = {k: both(v) for k, v in json.load(open("/w/targets.json")).items()}; LIM = float(open("/w/limit.txt").read()); MAX = 10
def lst(b): b.verts.index_update(); return [[v.index for v in f.verts] for f in b.faces]
def pack(b): F = lst(b); return len(b.verts), [(e.verts[0].index, e.verts[1].index) for e in b.edges], F
def clone(p):
    """made again from its lists (as leaving and entering edit mode does); keeps memory small"""
    b = bmesh.new(); v = [b.verts.new((0, 0, i)) for i in range(p[0])]; [b.edges.new((v[x], v[y])) for x, y in p[1]]; [b.faces.new([v[x] for x in f]) for f in p[2]]; return b
def ring(e):
    R = [e]; seen = {e}
    for l0 in list(e.link_loops):
        l = l0
        while l and len(l.face.verts) == 4:
            o = l.link_loop_next.link_loop_next
            if o.edge in seen: break
            seen.add(o.edge); R.append(o.edge); n = [x for x in o.edge.link_loops if x.face != o.face]; l = n[0] if len(n) == 1 else None
    return R
def moves(b):
    b.faces.ensure_lookup_table(); b.edges.ensure_lookup_table(); b.faces.index_update(); b.edges.index_update(); n = len(b.faces); M = []
    if n < MAX:
        M += [("face", (i,)) for i in range(n)]; pr = {tuple(sorted(f.index for f in e.link_faces)) for e in b.edges if len(e.link_faces) == 2}; M += [("face", p) for p in sorted(pr)]; M.append(("face", tuple(range(n)))) if n > 2 and any(e.is_boundary for e in b.edges) else None
        op = [e.index for e in b.edges if e.is_boundary]; M += [("edge", (i,)) for i in op]; M += [("edge", (i, j)) for i in op for j in op if i < j and set(b.edges[i].verts) & set(b.edges[j].verts)]
        if op: M += [("edge", tuple(op)), ("fill", ())]
        done = set()
        for e in b.edges:
            if e.index not in done: r = ring(e); done |= {x.index for x in r}; M.append(("cut", (e.index,)))
        M.append(("subdivide", ())) if n <= 2 else None
        nb = lambda i, j: bool(set(b.edges[i].verts) & set(b.edges[j].verts)); ch = [(i,) for i in op] + [(i, j) for i in op for j in op if i < j and nb(i, j)]
        ch3 = sorted({tuple(sorted((i, j, k))) for i in op for j in op if i != j and nb(i, j) for k in op if k not in (i, j) and nb(j, k) and len({v for x in (i, j, k) for v in b.edges[x].verts}) == 4})
        if n <= 5: M += [("mirror", c) for c in ch + ch3]
        M += [("F", (i, j)) for i in op for j in op if i < j and not nb(i, j)] + [("F", c) for c in ch3]
    if n > 1: M += [("delete", (i,)) for i in range(n)]
    return M
def do(b, m):
    b.faces.ensure_lookup_table(); b.edges.ensure_lookup_table(); k, i = m
    if k == "face": f = [b.faces[x] for x in i]; bmesh.ops.extrude_face_region(b, geom=f + list({e for x in f for e in x.edges}) + list({v for x in f for v in x.verts}))
    elif k == "edge": bmesh.ops.extrude_edge_only(b, edges=[b.edges[x] for x in i])
    elif k == "F": bmesh.ops.contextual_create(b, geom=[b.edges[x] for x in i])
    elif k == "mirror":                      # as the modifier writes it: corners, edges and faces again, a turned face keeps its first corner
        b.verts.index_update(); on = {v.index for x in i for v in b.edges[x].verts}; V = b.verts[:]; E0 = [(e.verts[0].index, e.verts[1].index) for e in b.edges]; F0 = [[v.index for v in f.verts] for f in b.faces]; m = {v.index: v if v.index in on else b.verts.new() for v in V}
        for x, y in E0:
            if not (x in on and y in on): b.edges.new((m[x], m[y]))
        for f in F0: b.faces.new([m[x] for x in [f[0]] + f[:0:-1]])
    elif k == "fill": bmesh.ops.holes_fill(b, edges=[e for e in b.edges if e.is_boundary])
    elif k == "cut": bmesh.ops.subdivide_edges(b, edges=ring(b.edges[i[0]]), cuts=1, quad_corner_type=1, use_only_quads=True, use_grid_fill=True)
    elif k == "subdivide": bmesh.ops.subdivide_edges(b, edges=b.edges[:], cuts=1, use_grid_fill=True)
    else: bmesh.ops.delete(b, geom=[b.faces[i[0]]], context=5)
def fresh(n):
    ops.clear()
    if n == "cube": ops.O.primitive_cube_add()
    elif n == "grid 3x2": ops.O.primitive_grid_add(x_subdivisions=3, y_subdivisions=2)
    else: ops.O.primitive_plane_add()
    if "modifier" in n: ops.apply("SUBSURF", levels=1)
    b = bmesh.new(); b.from_mesh(bpy.context.object.data)
    if "tool" in n: bmesh.ops.subdivide_edges(b, edges=b.edges[:], cuts=1, use_grid_fill=True)
    return b
b = fresh("square"); do(b, ("edge", (1,))); do(b, ("face", (0,))); do(b, ("cut", (0,))); T["PLANTED"] = both(lst(b))
seen = {}; level = []; hit = {}; tried = 0; t0 = time.time()
for n in ("square", "cube", "grid 3x2", "square, subdivided by the modifier", "square, subdivided by the tool"): b = fresh(n); seen[hash(both(lst(b)))] = 1; level.append((n, [], pack(b))); b.free()
depth = 0; stop = False
while level and not stop:
    nxt = []; depth += 1
    for n, q, b in level:
        if stop: break
        b0 = clone(b); mv = moves(b0); b0.free()
        for m in mv:
            if time.time() - t0 > LIM: stop = True; break
            c = clone(b)
            try: do(c, m)
            except Exception as e: c.free(); continue
            F = lst(c); tried += 1
            if not F or len(F) > 2 * MAX or any(len(f) != 4 for f in F) and len(F) > MAX: c.free(); continue
            k = both(F)
            for t in T:
                if k == T[t]: hit.setdefault(t, []).append((n, q + [m]))
            h = hash(k)
            if h in seen: c.free(); continue
            seen[h] = 1
            if len(F) <= MAX: nxt.append((n, q + [m], pack(c)))
            c.free()
    print("depth %d%s: %d sequences tried, %d different sets of faces, found so far %s, %.0f s" % (depth, " (part)" if stop else "", tried, len(seen), {k: len(v) for k, v in hit.items()}, time.time() - t0)); sys.stdout.flush(); level = nxt
for t in T:
    for h in hit.get(t, [])[:8]: print("SAME FACES, ANY ORDER |", t, "|", h[0], h[1])
    if t not in hit: print("NOT FOUND |", t)
json.dump(hit, open("/w/search2.json", "w"))
