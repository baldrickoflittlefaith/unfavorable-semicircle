"""The sleeve's chain from a start read from CULLET. Blender 2.79b. sh old.sh OLD WORK sleeve_given.py -> WORK/sleeve_given.json, WORK/sleeve_control.json"""
import sys, json, random; sys.path.insert(0, "/s"); from ops import *; from sleeve_edges import fits, R as ROUND
random.seed(12); junk = []; X = [(-1, 0), (-1, 1), (1, 1), (1, 0), (1, -1), (-1, -1)]
# rim corners 0..5 below (floor) and 6..11 above; wall k stands on floor corners k, k+1; floor split between corners. Wall 0 and wall 3 are the ends.
P = [(-2, -1), (-2, 1), (0, 1), (2, 1), (2, -1), (0, -1)]; V = [(x, y, 0) for x, y in P] + [(x, y, 2) for x, y in P]
def walls(order):
    out = {}
    for k in order: a, b = k, (k + 1) % 6; out[k] = [b, a, a + 6, b + 6] if k not in (3, 4) else [a, a + 6, b + 6, b]
    return out
W = walls(range(6)); F = [[0, 1, 2, 5], W[0], W[1], W[5], [5, 2, 3, 4], W[3], W[4], W[2]]; WW = [(k, k + 6) for k in range(6)]; RIM = [(k + 6, (k + 1) % 6 + 6) for k in range(6)]
def edges(fit):
    """13 kept edges in the fitted order, then the upper rim"""
    Pp, d, w = fit; E = []; w = list(w); s = WW[:]
    for i in range(13):
        if i in Pp: k, g = w.pop(0); e = (k, (k + 1) % 6); E.append(e if g == "+" else e[::-1])
        elif i == d: E.append((2, 5))
        else: E.append(s.pop(0))
    return E + RIM
def run(E):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    clear(); new(V, E, F); assert [set(e.vertices) for e in bpy.context.object.data.edges] == [set(e) for e in E]; apply("SUBSURF", levels=1); edit(); kill = {4 * c + j for c in range(8) for j in range(4) if F[c][j] > 5}; assert len(kill) == 12; floor = {4 * c + j for c in (0, 4) for j in range(4)}
    b = bm(); b.faces.ensure_lookup_table()
    for f in b.faces: f.material_index = int(f.index in floor)
    pick(faces=lambda f: f.index in kill); O.delete(type="FACE"); leave(); edit(); pick(faces=lambda f: f.material_index == 1)
    for f in bm().faces: f.material_index = 0
    for q in range(4): O.extrude_region_move()
    b = bm(); cap = {v for f in b.faces if f.select for v in f.verts}; ring = [f for f in b.faces if not f.select and any(v in cap for v in f.verts)]; assert len(ring) == 12
    for f in ring: f.material_index = 1
    O.delete(type="FACE"); pick(faces=lambda f: f.material_index == 1); O.extrude_region_move(); O.extrude_region_move(); leave(); return faces()
FT = {}
for f in fits(ROUND): FT[str(f)] = f
json.dump({k: [run(edges(f)) for _ in range(6)] for k, f in FT.items()}, open("/w/sleeve_given.json", "w")); C = {}
for c in range(200):
    E = edges(next(iter(FT.values())))[:13]; random.shuffle(E); E = [e if random.random() < .5 else e[::-1] for e in E]; C["control %d" % c] = [run(E + RIM) for _ in range(3)]
json.dump(C, open("/w/sleeve_control.json", "w"))
