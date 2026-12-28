"""The sleeve in full: ten-face box, subdivided once, one long half taken away, floor extruded, floor deleted, last ring extruded twice. Blender 2.79b. sh old.sh OLD WORK sleeve.py -> WORK/sleeve.json"""
import sys, json, random; sys.path.insert(0, "/s"); from ops import *; from sleeve_start import test; from collections import Counter
N, TRY, SAVE = 60, 1500, (0, 1); random.seed(11); out = {}; junk = []; got = Counter()
def up(v=(0, 0, 0)): O.extrude_region_move(TRANSFORM_OT_translate=dict(value=v))
def num(i): pick(faces=lambda f: f.index == i)
def quarter(how, k):
    if how == "modifier": O.primitive_plane_add(); apply("SUBSURF", levels=1)
    elif how == "tool": O.primitive_plane_add(); edit(); O.select_all(action="SELECT"); O.subdivide(number_cuts=1); leave()
    elif how == "grid": O.primitive_grid_add(x_subdivisions=3, y_subdivisions=3)
    elif how == "cube": O.primitive_cube_add()
    else: O.primitive_plane_add()
    if how != "square": edit(); pick(faces=lambda f: f.index != k); O.delete(type="FACE")
def box(how, k, i, sv):
    quarter(how, k); edit(); O.select_all(action="SELECT"); b = bm(); b.faces.ensure_lookup_table(); f = b.faces[0]; f.normal_update(); c = f.calc_center_median(); n = f.normal.copy(); up(tuple(n))
    if sv: leave(); edit()
    b = bm(); sd = [f for f in b.faces if abs((f.calc_center_median() - c).dot(n) - .5) < .01]; sd.sort(key=lambda f: tuple(round(x, 3) for x in f.calc_center_median())); O.select_all(action="DESELECT"); g = sd[i]; w = (g.calc_center_median() - c - n / 2) * 2; g.select_set(True); bmesh.update_edit_mesh(bpy.context.object.data); up(tuple(w)); leave()
KIND = [("square", 0)] + [(h, k) for h in ("modifier", "tool", "grid") for k in range(4)] + [("cube", k) for k in range(6)]
for h, k in KIND:
    for i in range(4):
        for sv in (0, 1):
            nm = "%s%s, extruded, %sside %d extruded" % (h, "" if h == "square" else " face %d kept" % k, "saved, " * sv, i); done = Counter()
            for t in range(120):
                junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
                clear(); box(h, k, i, sv); F = faces(); T = test(F) if len(F) == 10 else []; got[nm] += 1
                if not T: continue
                for fl in T:
                    if done[fl] >= N: continue
                    done[fl] += 1; a, b_, far = fl; fv = set(F[a]) | set(F[b_])
                    o = bpy.context.object; me = o.data.copy()
                    for s2 in SAVE:
                        for x in list(bpy.data.objects): bpy.data.objects.remove(x, True)
                        o = bpy.data.objects.new("b", me.copy()); bpy.context.scene.objects.link(o); bpy.context.scene.objects.active = o; o.select = True
                        apply("SUBSURF", levels=1); edit(); kill = {4 * c + j for c in range(10) for j in range(4) if F[c][j] not in fv}; assert len(kill) == 20
                        flo = [4 * c + j for c in (a, b_) for j in range(4)]; b = bm(); b.faces.ensure_lookup_table(); cn = [b.faces[x].verts[0].co.copy() for x in (4 * a, 4 * b_)]; key = {tuple(sorted(tuple(round(x, 4) for x in v.co) for v in b.faces[x].verts)) for x in flo}
                        pick(faces=lambda f: f.index in kill); O.delete(type="FACE")
                        if s2: leave(); edit()
                        pick(faces=lambda f: tuple(sorted(tuple(round(x, 4) for x in v.co) for v in f.verts)) in key)
                        for q in range(4): up((0, 0, 0))
                        b = bm(); cap = {v for f in b.faces if f.select for v in f.verts}; ring = [f for f in b.faces if not f.select and any(v in cap for v in f.verts)]; assert len(ring) == 12
                        for f in ring: f.material_index = 1
                        O.delete(type="FACE"); pick(faces=lambda f: f.material_index == 1); up(); up(); leave(); G = faces(); out.setdefault("%s | floor %d %d, far side %d %d | half taken away, %s" % (nm, a, b_, far[0], far[1], "saved" if s2 else "one go"), []).append(G)
json.dump(out, open("/w/sleeve.json", "w")); print("SLEEVE starts", len(out), "runs", sum(map(len, out.values())), "sizes", Counter(len(G) for v in out.values() for G in v))
