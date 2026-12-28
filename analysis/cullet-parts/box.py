"""Candidates for the rod and the open box, by the editor's own tools in Blender 2.79b. sh old.sh OLD WORK box.py -> WORK/rod.json, WORK/open.json"""
import sys, json, random, itertools; sys.path.insert(0, "/s"); from ops import *; from collections import Counter
random.seed(3); rod = {}; opn = {}; junk = []
def cut(axis, n=1):
    b = bm(); bmesh.ops.subdivide_edges(b, edges=[e for e in b.edges if abs((e.verts[0].co - e.verts[1].co).normalized()[axis]) > .99], cuts=n, quad_corner_type=1, use_only_quads=True, use_grid_fill=True); bmesh.update_edit_mesh(bpy.context.object.data)
def edgering(axis): O.select_mode(type="EDGE"); pick(edges=lambda e: abs((e.verts[0].co - e.verts[1].co).normalized()[axis]) > .99); O.subdivide_edgering(number_cuts=1); O.select_mode(type="FACE")
def toward(a, s):
    b = bm(); m = max(s * f.calc_center_median()[a] for f in b.faces); return lambda f: s * f.calc_center_median()[a] > m - 1e-4 and abs(f.normal[a]) > .99
def up(v=(0, 0, 1)): O.extrude_region_move(TRANSFORM_OT_translate=dict(value=v))
def sheet(k):
    clear()
    if k == "grid 3x2": O.primitive_grid_add(x_subdivisions=3, y_subdivisions=2); edit()
    elif k == "grid 2x3": O.primitive_grid_add(x_subdivisions=2, y_subdivisions=3); edit()
    else:
        O.primitive_plane_add(); edit(); w, a = k[6:-1], int(k[-1]); (cut if "cut" in w else edgering)(a)
SH = ["grid 3x2", "grid 2x3", "plane cut 0", "plane cut 1", "plane ring 0", "plane ring 1"]
def norm(n):
    if n: O.select_all(action="SELECT"); O.normals_make_consistent(inside=(n == 2))
def keep(D, n, r):
    if bpy.context.object.mode != "OBJECT": leave()
    D.setdefault(n, []).append(faces())
BOX = {"cube": lambda: (O.primitive_cube_add(), edit()), "cylinder 4": lambda: (O.primitive_cylinder_add(vertices=4), edit())}
def square():
    O.primitive_plane_add(); edit(); O.select_all(action="SELECT"); up()
def edges4(order):
    O.primitive_plane_add(); edit("EDGE"); O.select_all(action="SELECT"); O.extrude_edges_move(TRANSFORM_OT_translate=dict(value=(0, 0, 2)))
    O.select_mode(type="EDGE"); pick(edges=lambda e: e.is_boundary); O.edge_face_add() if order else O.fill_holes(sides=0); O.select_mode(type="FACE")
BOX["square extruded"] = square; BOX["square, four edges extruded, F"] = lambda: edges4(1); BOX["square, four edges extruded, fill holes"] = lambda: edges4(0)
BOX["square, Solidify"] = lambda: (O.primitive_plane_add(), apply("SOLIDIFY", thickness=1), edit())
def two(): O.primitive_plane_add(); edit("EDGE"); O.primitive_plane_add(location=(0, 0, 2)); O.select_all(action="SELECT"); O.bridge_edge_loops(); O.select_mode(type="FACE")
BOX["two squares bridged"] = two
def lose(i): b = bm(); b.faces.ensure_lookup_table(); O.select_all(action="DESELECT"); [b.faces[j].select_set(True) for j in i]; b.select_flush_mode(); bmesh.update_edit_mesh(bpy.context.object.data); O.delete(type="ONLY_FACE")
def again(): leave(); edit()
ROUNDS = 60
for r in range(ROUNDS):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    for k in SH:
        for how in ("extrude", "Solidify -1", "Solidify 0", "Solidify 1"):
            for n in (0, 1, 2):
                if "Sol" in how and r > 1: continue
                sheet(k)
                if how == "extrude": O.select_all(action="SELECT"); up(); norm(n)
                else: leave(); apply("SOLIDIFY", thickness=.5, offset=float(how.split()[1])); edit(); norm(n)
                keep(rod, "%s, %s%s" % (k, how, ["", ", normals outside", ", normals inside"][n]), r)
    for k in BOX:
        fix = "extruded" not in k or "four" in k
        if fix and r > 1: continue
        for a in range(3):
            if "cylinder" not in k: clear(); BOX[k](); cut(a); keep(rod, "%s, cut along %d" % (k, a), r)
            for s in (1, -1): clear(); BOX[k](); f = toward(a, s); (pick(faces=f), up(tuple(s * (i == a) for i in range(3))), keep(rod, "%s, side %d %d extruded" % (k, a, s), r)) if pick(faces=f) else None
        if "cylinder" in k: clear(); BOX[k](); cut(2); keep(rod, "%s, cut along 2" % k, r)
        for a in range(3):
            for sv in (0, 1):
                for i in range(6):
                    clear(); BOX[k](); lose([i]); again() if sv else None; cut(a) if "cylinder" not in k else cut(2); keep(opn, "%s, face %d deleted, %scut along %d" % (k, i, "saved, " * sv, a), r)
            for i, j in itertools.combinations(range(10), 2):
                clear(); BOX[k](); cut(a) if "cylinder" not in k else cut(2)
                if len(bm().faces) == 10: lose([i, j]); keep(opn, "%s, cut along %d, faces %d %d deleted" % (k, a, i, j), r)
json.dump(rod, open("/w/rod.json", "w")); json.dump(opn, open("/w/open.json", "w")); print("CANDIDATES rod", len(rod), "open box", len(opn))
