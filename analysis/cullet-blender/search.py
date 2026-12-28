"""All short sequences of plain modelling steps in the real Blender, against CULLET's lists. env/bin/python -B search.py WORK/cages.json SECONDS"""
import bpy, bmesh, sys, json, time, zlib; from look import undo, name
C = json.load(open(sys.argv[1])); LIM = float(sys.argv[2]); part = lambda p: [c for q, c, w in C if q == p]; flip = lambda F: [[f[0]] + f[:0:-1] for f in F]
def start(kind):
    b = bmesh.new()
    if kind == "cube": bmesh.ops.create_cube(b, size=2)
    elif kind == "square": bmesh.ops.create_grid(b, x_segments=1, y_segments=1, size=1)
    else: bmesh.ops.create_cone(b, cap_ends=True, segments=32, radius1=1, radius2=1, depth=2)
    return again(b)
def again(b): me = bpy.data.meshes.new("t"); b.to_mesh(me); c = bmesh.new(); c.from_mesh(me); b.free(); bpy.data.meshes.remove(me); return c
def out(b): b.verts.index_update(); return [[l.vert.index for l in f.loops] for f in b.faces]
def ring(e):
    """edges a loop cut through e would cut"""
    R = [e]; seen = {e}
    for l0 in list(e.link_loops):
        l = l0
        while l and len(l.face.verts) == 4:
            o = l.link_loop_next.link_loop_next
            if o.edge in seen: break
            seen.add(o.edge); R.append(o.edge); n = [x for x in o.edge.link_loops if x.face != o.face]; l = n[0] if len(n) == 1 else None
    return R
def steps(b, drum):
    b.faces.ensure_lookup_table(); b.edges.ensure_lookup_table(); b.edges.index_update(); S = []; done = set()
    big = [i for i, f in enumerate(b.faces) if not drum or len(f.verts) == 32]
    for i in big: S += [("extrude", i), ("delete", i)] + ([("inset", i)] if drum else [])
    for i, e in enumerate(b.edges):
        if drum and len(e.link_faces) and any(len(f.verts) == 32 for f in e.link_faces): continue
        if i not in done: r = ring(e); done |= {x.index for x in r}; S += [("cut%d" % n, i) for n in ((1, 2, 3) if drum else (1, 2))] if len(r) > 1 else []
    if any(len(e.link_faces) == 1 for e in b.edges): S.append(("fill", 0))
    return [s for s in S if s]
def do(b, s):
    b.faces.ensure_lookup_table(); b.edges.ensure_lookup_table(); op, i = s
    if op == "extrude":
        f = b.faces[i]; f.normal_update(); n = f.normal.copy(); r = bmesh.ops.extrude_face_region(b, geom=[f] + list(f.edges) + list(f.verts))["geom"]; bmesh.ops.translate(b, vec=n, verts=[x for x in r if isinstance(x, bmesh.types.BMVert)])
    elif op == "delete": bmesh.ops.delete(b, geom=[b.faces[i]], context="FACES")
    elif op == "inset": bmesh.ops.inset_region(b, faces=[b.faces[i]], thickness=.05, use_even_offset=True)
    elif op == "fill": bmesh.ops.holes_fill(b, edges=[e for e in b.edges if len(e.link_faces) == 1])
    else: bmesh.ops.subdivide_edges(b, edges=ring(b.edges[i]), cuts=int(op[3]), quad_corner_type="PATH", use_grid_fill=True)
g, _ = undo(flip(part(30))); h, _ = undo(part(33)); h, _ = undo(h)
T = {"rod, one subdivision undone": g, "open box, two undone": h, "small box (part 6)": part(6), "small box (part 12)": part(12), "drum": part(28)}
W = {}
for n, A in T.items(): W[str(name(A))] = n; W[str(name(flip(A)))] = n + " (turned over)"
MAX = 14
b = start("cube")                 # planted control: a list made by three known steps must be found
for x in (("cut1", 0), ("delete", 1), ("extrude", 2)): do(b, x); b = again(b)
W[str(name(out(b)))] = "PLANTED CONTROL"; b.free()
def go(kind, saved, limit):
    """breadth first; every state is made again from the start, so memory order is that of a real sequence"""
    t0 = time.time(); level = [[]]; seen = set(); tried = 0; lost = 0; hits = []; depth = 0; drum = kind == "cylinder"; cut = False
    while level:
        nxt = []
        for q in level:
            if time.time() - t0 > limit: cut = True; break
            b = start(kind)
            try:
                for s in q:
                    do(b, s)
                    if saved: b = again(b)
            except IndexError: b.free(); lost += 1; continue      # without saving, places in the list can differ from run to run
            F = out(b); k = str(name(F)); tried += 1
            if k in W: hits.append((W[k], q))
            if k not in seen or not saved and len(q) < 2:
                seen.add(k)
                if len(F) < (130 if drum else MAX): nxt += [q + [x] for x in steps(b, drum)]
            b.free()
        if cut: break
        level = nxt; depth += 1
    print("%-8s %s: %d sequences, %d different lists, all sequences up to %d steps%s" % (kind, "saved between" if saved else "one go", tried, len(seen), depth - 1, " and part of the next" if cut else ""), "| not repeatable, left out: %d" % lost); per = {}
    for n, q in hits: per.setdefault(n, []).append(q)
    for n in per: print("    CORNER FOR CORNER:", n, "|", len(per[n]), "sequences, shortest:", min(per[n], key=len))
    sys.stdout.flush()
for kind in ("cube", "square", "cylinder"):
    for saved in (True, False): go(kind, saved, LIM)
