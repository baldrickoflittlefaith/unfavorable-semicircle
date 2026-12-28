"""Boxes of ten faces, subdivided once, two joined faces extruded three times. Blender 2.79b. sh old.sh OLD WORK sleeve2.py"""
import sys, json, random; sys.path.insert(0, "/s"); from ops import *; from collections import Counter
random.seed(4); junk = []; R1 = [9, 2, 11, 6, 7, 3, 0, 5, 8, 4, 10, 1]; R2 = [8, 10, 2, 6, 11, 9, 3, 5, 0, 7, 4, 1]; R3 = [1, 8, 10, 2, 6, 11, 9, 3, 5, 0, 7, 4]
def E_(F):
    E = {}
    for i, f in enumerate(F):
        for k in range(len(f)): E.setdefault(frozenset((f[k], f[(k + 1) % len(f)])), []).append(i)
    return E
def up(v=(0, 0, 0)): O.extrude_region_move(TRANSFORM_OT_translate=dict(value=v))
def cut(a, ring):
    if ring: O.select_mode(type="EDGE"); pick(edges=lambda e: abs((e.verts[0].co - e.verts[1].co).normalized()[a]) > .99); O.subdivide_edgering(number_cuts=1); O.select_mode(type="FACE")
    else: b = bm(); bmesh.ops.subdivide_edges(b, edges=[e for e in b.edges if abs((e.verts[0].co - e.verts[1].co).normalized()[a]) > .99], cuts=1, quad_corner_type=1, use_only_quads=True, use_grid_fill=True); bmesh.update_edit_mesh(bpy.context.object.data)
def side(i): pick(faces=lambda f: f.index == i)
def cubeside(i): O.primitive_cube_add(); edit(); side(i); up((0, 0, .1))
def cubecut(a, r): O.primitive_cube_add(); edit(); cut(a, r)
def quarter(how, k):
    O.primitive_plane_add()
    if how == "modifier": apply("SUBSURF", levels=1)
    edit()
    if how == "tool": O.select_all(action="SELECT"); O.subdivide(number_cuts=1)
    if how != "none": leave(); edit(); pick(faces=lambda f: f.index != k); O.delete(type="FACE")
def two(how, k, i): quarter(how, k); O.select_all(action="SELECT"); up((0, 0, 1)); sd = 0; b = bm(); b.faces.ensure_lookup_table(); s = [f.index for f in b.faces if abs(f.calc_center_median().z - .5) < .01]; side(s[i]); up((0, 0, .1))
def rod(e): O.primitive_plane_add(); edit(); O.select_all(action="SELECT"); bpy.ops.transform.translate(value=[(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)][e]); leave(); apply("MIRROR", use_x=e % 2 == 0, use_y=e % 2 == 1, use_mirror_merge=True); edit(); O.select_all(action="SELECT"); up((0, 0, 1))
M = {}
for i in range(6): M["cube, side %d extruded" % i] = lambda i=i: cubeside(i)
for a in range(3):
    for r in (0, 1): M["cube, cut along %d%s" % (a, " (edge ring)" * r)] = lambda a=a, r=r: cubecut(a, r)
for e in range(4): M["square mirrored at edge %d, extruded" % e] = lambda e=e: rod(e)
for i in range(4):
    M["square extruded, side %d extruded" % i] = lambda i=i: two("none", 0, i)
    for h in ("modifier", "tool"):
        for k in range(4): M["quarter %d (%s) extruded, side %d extruded" % (k, h, i)] = lambda h=h, k=k, i=i: two(h, k, i)
def cyc(x): k = x.index(min(x)); return tuple(x[k:] + x[:k])
def ring12(F, floor):
    """the floor's twelve outer edges in ring order -> number"""
    E = E_(F); ed = [e for e, x in E.items() if sum(i in floor for i in x) == 1]; adj = {}
    for e in ed: a, b = e; adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    if len(ed) != 12 or any(len(v) != 2 for v in adj.values()): return None
    s = min(adj); L = [s, adj[s][0]]
    while len(L) < 12: L.append([x for x in adj[L[-1]] if x != L[-2]][0])
    return {frozenset((L[i], L[(i + 1) % 12])): i for i in range(12)}
WANT = {tuple(cyc([(d * x + s) % 12 for x in r]) for r in (R1, R2, R3)) for d in (1, -1) for s in range(12)}
W1 = {w[0] for w in WANT}; W23 = {w[1:] for w in WANT}; tried = 0; res = {}; cand = set()
for t in range(12):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    for nm in M:
        for turn in (0, 1):
            clear(); M[nm]()
            if turn: O.select_all(action="SELECT"); O.flip_normals()
            leave(); F = faces()
            if len(F) != 10: continue
            apply("SUBSURF", levels=1); me = bpy.context.object.data.copy(); G = [list(p.vertices) for p in me.polygons]
            for e, x in E_(F).items():
                if len(x) != 2: continue
                fl = {4 * c + j for c in x for j in range(4)}; r0 = ring12(G, fl); fv = set(F[x[0]]) | set(F[x[1]]); E = E_(F); walls = {i for y, z in E.items() if set(z) & set(x) for i in z} - set(x)
                if r0 is None or len(walls) != 6: continue
                keep = {4 * c + j for c in walls for j in range(4) if F[c][j] in fv} | fl
                for whole in (0, 1):
                    for o in list(bpy.data.objects): bpy.data.objects.remove(o, True)
                    ob = bpy.data.objects.new("b", me.copy()); bpy.context.scene.objects.link(ob); bpy.context.scene.objects.active = ob; ob.select = True
                    for i, p in enumerate(ob.data.polygons): p.material_index = int(i in fl)
                    edit()
                    if not whole: pick(faces=lambda f: f.index not in keep); O.delete(type="FACE"); leave(); edit()
                    pick(faces=lambda f: f.material_index == 1); [up() for _ in range(3)]; leave(); H = faces(); mi = [p.material_index for p in ob.data.polygons]
                    # sides = coloured faces outside the last cap; ring by ring from the cap; order written: freed places last first, then new
                    n0 = 20 if not whole else 40; base = sorted(i for i in range(n0) if mi[i]); s1 = base[::-1] + [n0 + 8 + i for i in range(4)]; c1 = list(range(n0, n0 + 8)); c2 = list(range(n0 + 12, n0 + 20)); s2 = c1[::-1] + [n0 + 20 + i for i in range(4)]; c3 = list(range(n0 + 24, n0 + 32)); s3 = c2[::-1] + [n0 + 32 + i for i in range(4)]; assert len(H) == n0 + 36
                    col = ring12(H, set(c3)); up_ = {}; out = []
                    for s in (s3, s2, s1):
                        q = []; nxt = {}
                        for i in s:
                            f = H[i]; es = [frozenset((f[k], f[(k + 1) % 4])) for k in range(4)]; h = [g for g in es if g in col]; assert len(h) == 1; q.append(col[h[0]]); nxt[es[(es.index(h[0]) + 2) % 4]] = col[h[0]]
                        col = nxt; out.append(cyc(q))
                    w = tuple(out[::-1]); key = (nm, " turned" * turn, tuple(x), "whole box" if whole else "half kept"); tried += 1; cand.add(key); z = res.setdefault(key, Counter()); z["all three"] += w in WANT; z["first"] += w[0] in W1; z["2nd and 3rd"] += w[1:] in W23; z["runs"] += 1; z["same"] += min(cyc([(x + s) % 12 for x in out[-2]]) for s in range(12)) == min(cyc([(x + s) % 12 for x in out[-3]]) for s in range(12))
sys.stderr.flush(); print("\ncandidates", len(cand), "| runs", tried, "| with a full ring of 12:", sum(z["runs"] for z in res.values()), "| 2nd and 3rd round the same round (as in the sleeve):", sum(z["same"] for z in res.values()))
for what in ("all three", "2nd and 3rd", "first"):
    h = [k for k in res if res[k][what]]; print(what, "rounds the sleeve's:", len(h), "candidates"); [print("   ", k, dict(res[k])) for k in h[:12]]
