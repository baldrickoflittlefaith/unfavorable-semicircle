"""Open box: one face kept of several, extruded, one side extruded. Blender 2.79b. sh old.sh OLD WORK box5.py -> WORK/open5.json"""
import sys, json, random; sys.path.insert(0, "/s"); from ops import *; from mathutils import Vector
random.seed(7); out = {}; junk = []
def num(i): pick(faces=lambda f: f.index == i)
def up(v): O.extrude_region_move(TRANSFORM_OT_translate=dict(value=v))
def tool(): O.primitive_plane_add(); edit(); O.select_all(action="SELECT"); O.subdivide(number_cuts=1); leave()
M = {"square in quarters (modifier)": (4, lambda: (O.primitive_plane_add(), apply("SUBSURF", levels=1))), "square in quarters (Subdivide tool)": (4, tool), "grid 3x3": (4, lambda: O.primitive_grid_add(x_subdivisions=3, y_subdivisions=3)), "cube": (6, O.primitive_cube_add)}
for r in range(150):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    for k, (n, mk) in M.items():
        for keep in range(n):
            for i in range(4):
                for sv in (0, 1):
                    clear(); mk(); edit(); pick(faces=lambda f: f.index != keep); O.delete(type="FACE")
                    if sv: leave(); edit()
                    O.select_all(action="SELECT"); b = bm(); b.faces.ensure_lookup_table(); f = b.faces[0]; f.normal_update(); c = f.calc_center_median(); nn = f.normal.copy(); f.select_set(True); up(tuple(nn)); b = bm()
                    sd = [f for f in b.faces if abs((f.calc_center_median() - c).dot(nn) - .5) < .01]; assert len(sd) == 4; sd.sort(key=lambda f: tuple(round(x, 3) for x in f.calc_center_median())); O.select_all(action="DESELECT"); g = sd[i]; w = (g.calc_center_median() - c - nn / 2) * 2; g.select_set(True); bmesh.update_edit_mesh(bpy.context.object.data); up(tuple(w)); leave(); F = faces()
                    if len(F) == 10: out.setdefault("%s, face %d kept, %sextruded, side %d extruded" % (k, keep, "saved, " * sv, i), []).append(F)
json.dump(out, open("/w/open5.json", "w")); print(len(out))
