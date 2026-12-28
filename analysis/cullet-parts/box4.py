"""Open box: a square extruded, one side extruded, two faces deleted. Blender 2.79b. sh old.sh OLD WORK box4.py -> WORK/open4.json"""
import sys, json, random, itertools; sys.path.insert(0, "/s"); from ops import *
random.seed(7); out = {}; junk = []
def num(i): pick(faces=lambda f: f.index == i)
def up(v): O.extrude_region_move(TRANSFORM_OT_translate=dict(value=v))
for r in range(300):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    for i in range(2, 6):
        for sv in (0, 1):
            clear(); O.primitive_plane_add(); edit(); O.select_all(action="SELECT"); up((0, 0, 2))
            if sv: leave(); edit()
            b = bm(); b.faces.ensure_lookup_table(); b.faces.index_update(); num(i); up(tuple((b.faces[i].calc_center_median() - __import__("mathutils").Vector((0, 0, 1))) * 2)); leave(); F = faces()
            out.setdefault("square extruded, %sside %d extruded" % ("saved, " * sv, i), []).append(F)
json.dump(out, open("/w/open4.json", "w"))
