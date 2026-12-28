"""Rod and open box, second set of candidates, Blender 2.79b. sh old.sh OLD WORK box2.py -> WORK/rod2.json, WORK/open2.json"""
import sys, json, random; sys.path.insert(0, "/s"); from ops import *
random.seed(5); rod = {}; opn = {}; junk = []; ROUNDS = 400
def up(v): O.extrude_region_move(TRANSFORM_OT_translate=dict(value=v))
def keep(D, n):
    if bpy.context.object.mode != "OBJECT": leave()
    D.setdefault(n, []).append(faces())
def num(i, what="faces"):
    b = bm(); s = getattr(b, what); s.ensure_lookup_table(); s.index_update(); O.select_all(action="DESELECT"); s[i].select_set(True); b.select_flush_mode(); bmesh.update_edit_mesh(bpy.context.object.data)
def again(): leave(); edit()
for r in range(ROUNDS):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    for i in range(4):
        for sv in (0, 1):
            clear(); O.primitive_plane_add(); edit("EDGE"); num(i, "edges"); O.extrude_edges_move(TRANSFORM_OT_translate=dict(value=[(-2, 0, 0), (0, -2, 0), (2, 0, 0), (0, 2, 0)][i])); O.select_mode(type="FACE"); again() if sv else None
            O.select_all(action="SELECT"); up((0, 0, 1)); keep(rod, "square, edge %d extruded, %sboth faces extruded" % (i, "saved, " * sv))
    for i in range(2, 6):
        for sv in (0, 1):
            clear(); O.primitive_plane_add(); edit(); O.select_all(action="SELECT"); up((0, 0, 2)); num(i); O.delete(type="FACE")
            again() if sv else None
            pick(faces=lambda f: f.calc_center_median().z > 1.9); up((0, 0, 2)); keep(opn, "square extruded, side %d deleted, %scap extruded" % (i, "saved, " * sv))
json.dump(rod, open("/w/rod2.json", "w")); json.dump(opn, open("/w/open2.json", "w"))
