"""Starting shapes made by the real Blender (bpy 4.2.23): their faces in Blender's order, corners in order. env/bin/python -B build.py WORK/built.json"""
import bpy, bmesh, sys, json, itertools
from mathutils import Matrix, Vector
OUT = {}; X, Y, Z = 0, 1, 2
def dump(bm): bm.verts.index_update(); return [[l.vert.index for l in f.loops] for f in bm.faces]
def rt(bm):                       # leave edit mode and enter it again: the list is written out and read back
    me = bpy.data.meshes.new("m"); bm.to_mesh(me); b = bmesh.new(); b.from_mesh(me); bm.free(); return b
def cube(): bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); return rt(bm)
def cyl(ends, tris=False): bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=ends, cap_tris=tris, segments=32, radius1=1, radius2=1, depth=2); return rt(bm)
def ring(bm, axis, end=None):     # edges along an axis (those at the far end only, if asked)
    es = [e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co).normalized()[axis]) > .99]
    if end: m = max(end * (e.verts[0].co[axis] + e.verts[1].co[axis]) for e in es); es = [e for e in es if end * (e.verts[0].co[axis] + e.verts[1].co[axis]) > m - 1e-4]
    return es
def loopcut(bm, axis, n, end=None): bmesh.ops.subdivide_edges(bm, edges=ring(bm, axis, end), cuts=n, quad_corner_type="PATH", use_grid_fill=True); return bm
def extrude(bm, faces, move):
    r = bmesh.ops.extrude_face_region(bm, geom=list(faces) + list({e for f in faces for e in f.edges}) + list({v for f in faces for v in f.verts}), use_keep_orig=False)["geom"]
    # as the editor does it (E key): the old face goes when it is not an outside sheet
    v = [g for g in r if isinstance(g, bmesh.types.BMVert)]; bmesh.ops.translate(bm, vec=move, verts=v); return [g for g in r if isinstance(g, bmesh.types.BMFace)]
def side(bm, axis, s): m = max(s * f.calc_center_median()[axis] for f in bm.faces); return [f for f in bm.faces if s * f.calc_center_median()[axis] > m - 1e-4 and abs(f.normal[axis]) > .99]
def ax(a, s): v = Vector((0, 0, 0)); v[a] = s; return v
def keep(name, bm): OUT[name] = dump(bm); bm.free()
keep("cube", cube())
for a in range(3):
    for w in (0, 1):
        t = " (saved between)" * w; r = rt if w else (lambda b: b)
        keep("box113: loop cut 2, axis %d%s" % (a, t), loopcut(cube(), a, 2)) if not w else None
        for e in (-1, 1): keep("box113: loop cut 1 twice, axis %d, second at end %d%s" % (a, e, t), loopcut(r(loopcut(cube(), a, 1)), a, 1, e)); keep("box112: extrude end %d of axis %d%s" % (e, a, t), (lambda b: (extrude(b, side(b, a, e), ax(a, e)), r(b))[1])(cube()))
        for e in (-1, 1):
            b = cube(); extrude(b, side(b, a, e), ax(a, e)); b = r(b); b.normal_update(); extrude(b, side(b, a, e), ax(a, e)); keep("box113: extrude twice, end %d of axis %d%s" % (e, a, t), b)
    keep("box112: loop cut 1, axis %d" % a, loopcut(cube(), a, 1))
for back in (0, 1):               # a square, extruded three times
    for w in (0, 1):
        b = bmesh.new(); bmesh.ops.create_grid(b, x_segments=1, y_segments=1, size=1); b = rt(b); fs = list(b.faces)
        for k in range(3):
            r = bmesh.ops.extrude_face_region(b, geom=list(fs) + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts}), use_keep_orig=(k == 0 and back == 0))["geom"]; bmesh.ops.translate(b, vec=(0, 0, 1), verts=[g for g in r if isinstance(g, bmesh.types.BMVert)])
            if w: b = rt(b)
            b.normal_update(); m = max(f.calc_center_median().z for f in b.faces); fs = [f for f in b.faces if f.calc_center_median().z > m - 1e-4]
        keep("box113: square extruded three times%s%s" % (", first square lost" * back, " (saved between)" * w), b)
b = bmesh.new()                   # twenty squares at once
for i in range(20): bmesh.ops.create_grid(b, x_segments=1, y_segments=1, size=1, matrix=Matrix.Translation((3 * i, 0, 0)))
b = rt(b); fs = list(b.faces)
for k in range(3):
    r = bmesh.ops.extrude_face_region(b, geom=list(fs) + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts}), use_keep_orig=(k == 0))["geom"]; bmesh.ops.translate(b, vec=(0, 0, 1), verts=[g for g in r if isinstance(g, bmesh.types.BMVert)]); b = rt(b); m = max(f.calc_center_median().z for f in b.faces); fs = [f for f in b.faces if f.calc_center_median().z > m - 1e-4]
keep("twenty squares extruded three times", b)
for ends, nm in ((True, "n-gon ends"),):
    keep("drum: cylinder 32, %s, no cuts" % nm, cyl(ends)); keep("drum: %s, loop cut 3" % nm, loopcut(cyl(ends), Z, 3))
    for e in (-1, 1):
        b = loopcut(cyl(ends), Z, 1); keep("drum: %s, loop cut 1 then 2 at end %d" % (nm, e), loopcut(b, Z, 2, e)); b = loopcut(cyl(ends), Z, 2); keep("drum: %s, loop cut 2 then 1 at end %d" % (nm, e), loopcut(b, Z, 1, e))
        for seq in itertools.product("EI", repeat=3):
            b = cyl(ends)
            for s in seq:
                b.normal_update(); m = max(e * f.calc_center_median().z for f in b.faces if len(f.verts) == 32); f = [f for f in b.faces if len(f.verts) == 32 and e * f.calc_center_median().z > m - 1e-4]
                if s == "E": extrude(b, f, (0, 0, e))
                else: bmesh.ops.inset_region(b, faces=f, thickness=.1, use_even_offset=True)
                b = rt(b)
            keep("drum: %s, end %d, %s" % (nm, e, "".join(seq)), b)
keep("drum: triangle ends", cyl(True, True)); keep("drum: no ends", cyl(False))
# the open box: the box 1x1x2 less a long side
for nm in [k for k in OUT if k.startswith("box112")]:
    F = OUT[nm]
    for i, j in itertools.combinations(range(10), 2):
        if len(set(F[i]) & set(F[j])) == 2: OUT["open: %s without faces %d and %d" % (nm, i, j)] = [f for k, f in enumerate(F) if k not in (i, j)]
# subdivision, by the modifier: a cube, a 5-sided face
def subsurf(me, lev):
    ob = bpy.data.objects.new("o", me); bpy.context.collection.objects.link(ob); m = ob.modifiers.new("s", "SUBSURF"); m.levels = lev; m.render_levels = lev
    e = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); return [list(p.vertices) for p in e.polygons], [list(v.co) for v in e.vertices]
b = cube(); me = bpy.data.meshes.new("c"); b.to_mesh(me)
sub = {str(l): subsurf(me, l) for l in (1, 3)}
me = bpy.data.meshes.new("p"); me.from_pydata([(1, 0, 0), (.3, 1, 0), (-.8, .6, 0), (-.8, -.6, 0), (.3, -1, 0)], [], [(0, 1, 2, 3, 4)]); sub["pentagon3"] = subsurf(me, 3)
json.dump(dict(lists=OUT, sub=sub, version=bpy.app.version_string), open(sys.argv[1], "w")); print(bpy.app.version_string, len(OUT), "lists")
