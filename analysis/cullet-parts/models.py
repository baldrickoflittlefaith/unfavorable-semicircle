"""The reproduced starting shapes with their corners' places, for the figure. Blender 2.79b. sh old.sh OLD WORK models.py -> WORK/models.json (needs WORK/want.json: the parts' lists)"""
import sys, json, random; sys.path.insert(0, "/s"); from ops import *
W = json.load(open("/w/want.json")); out = {}; random.seed(9); junk = []
def name(F): r = {}; return [[r.setdefault(x, len(r)) for x in f] for f in F]
def up(v): O.extrude_region_move(TRANSFORM_OT_translate=dict(value=v))
def drum(): O.primitive_cylinder_add(vertices=32); edit(); pick(faces=lambda f: len(f.verts) == 32 and f.calc_center_median().z < 0); O.bevel(offset=.35, segments=3)
def rod(): O.primitive_plane_add(); edit(); O.select_all(action="SELECT"); bpy.ops.transform.translate(value=(1, 0, 0)); leave(); apply("MIRROR", use_x=True, use_mirror_merge=True); edit(); O.select_all(action="SELECT"); up((0, 0, 2))
def opn():
    O.primitive_plane_add(); edit(); O.select_all(action="SELECT"); O.subdivide(number_cuts=1); pick(faces=lambda f: f.index != 0); O.delete(type="FACE"); O.select_all(action="SELECT"); up((0, 0, 1)); b = bm(); sd = [f for f in b.faces if abs(f.calc_center_median().z - .5) < .01]; g = min(sd, key=lambda f: tuple(round(x, 3) for x in f.calc_center_median())); c = g.calc_center_median(); O.select_all(action="DESELECT"); g.select_set(True); bmesh.update_edit_mesh(bpy.context.object.data); up(((c.x - .5) * 2, 0, 0)); pick(faces=lambda f: f.index in (0, 7)); O.delete(type="FACE")
def hollow(): O.primitive_cube_add(); apply("SUBSURF", levels=1, subdivision_type="SIMPLE"); edit(); pick(faces=lambda f: f.index // 4 != 1); O.delete(type="FACE"); leave(); edit(); O.select_all(action="SELECT"); [up((0, .5, 0)) for _ in range(3)]
for k, fn in (("drum", drum), ("rod", rod), ("open", opn), ("hollow", hollow)):
    for t in range(2000):
        junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
        clear(); fn(); leave(); F = faces()
        if k == "hollow" or name(F) in W[k]: out[k] = dict(F=F, V=[list(v.co) for v in bpy.context.object.data.vertices], tries=t + 1); break
json.dump(out, open("/w/models.json", "w")); print({k: out[k]["tries"] for k in out})
