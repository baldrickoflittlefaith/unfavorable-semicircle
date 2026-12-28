"""Twenty squares extruded three times in Blender 2.79b. sh old.sh OLD WORK blocks.py -> WORK/blocks.json (every different list, with its count)"""
import sys, json, random, time; sys.path.insert(0, "/s"); from ops import *
S = json.load(open("/w/blocks_start.json")); random.seed(1); out = {}; keep = []; tmp = bpy.data.meshes.new("t")
def made(nm):
    V, E, F = S[nm]; b = bmesh.new(); v = [b.verts.new(x) for x in V]; [b.edges.new((v[x], v[y])) for x, y in E]; [b.faces.new([v[x] for x in f]) for f in F]; me = bpy.data.meshes.new(nm); b.to_mesh(me); b.free(); return me
def name(F): r = {}; return [[r.setdefault(x, len(r)) for x in f] for f in F]
for nm, N in (("read", 6000), ("plain", 1000)):
    me = made(nm); assert [sorted(e.vertices) for e in me.edges] == S[nm][1]
    t0 = time.time()
    for t in range(N):
        if time.time() - t0 > (90 if nm == "read" else 30): break
        keep[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
        saved = t % 2; b = bmesh.new(); b.from_mesh(me); fs = list(b.faces)
        for k in range(3):
            r = bmesh.ops.extrude_face_region(b, geom=fs + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts}))["geom"]; bmesh.ops.translate(b, vec=(0, 0, 1), verts=[x for x in r if isinstance(x, bmesh.types.BMVert)]); fs = [x for x in r if isinstance(x, bmesh.types.BMFace)]
            if saved: b.to_mesh(tmp); b.free(); b = bmesh.new(); b.from_mesh(tmp); fs = [f for f in b.faces if all(abs(v.co.z - k - 1) < .01 for v in f.verts)]
        bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.verts.index_update(); k = json.dumps(name([[v.index for v in f.verts] for f in b.faces])); b.free(); d = out.setdefault("%s, %s" % (nm, "saved between" if saved else "one go"), {}); d[k] = d.get(k, 0) + 1
junk = []
for t in range(200):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    clear(); ob = bpy.data.objects.new("o", made("read")); bpy.context.scene.objects.link(ob); bpy.context.scene.objects.active = ob; ob.select = True; edit(); O.select_all(action="SELECT"); [O.extrude_region_move(TRANSFORM_OT_translate=dict(value=(0, 0, 1))) for _ in range(3)]; O.select_all(action="SELECT"); O.normals_make_consistent(inside=False); leave(); k = json.dumps(name(faces())); d = out.setdefault("read, the editor's own tool, one go", {}); d[k] = d.get(k, 0) + 1
json.dump(out, open("/w/blocks.json", "w")); print({k: (len(v), sum(v.values())) for k, v in out.items()})
