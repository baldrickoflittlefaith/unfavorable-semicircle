"""Open edges for F7: middles of the edges with one face (circle: all), in the order of Blender 2.78c's edge list, with the end points.  sh bl.sh bases.py -> w/bases.npz"""
import sys; sys.argv += ["99", "100"]; exec(open("/s/gen.py").read().split("seen = set()")[0])
def edge(me, all_=False):
    k = {}
    for p in me.polygons:
        for e in p.edge_keys: k[e] = k.get(e, 0) + 1
    E = [e.vertices[:] for e in me.edges if all_ or k.get(tuple(sorted(e.vertices)), 0) == 1]; return np.array([[me.vertices[i].co[:] for i in e] for e in E])
def make(s): s(); ob = ctx.object; ob.location = (0, 0, 0); me = ob.data.copy(); bpy.data.objects.remove(ob, True); return me
out = {"circle 32": edge(make(lambda: M.primitive_circle_add(vertices=32)), True), "square, 3 times": edge(STEP["sub3"](make(START["plane"]))), "grid 8": edge(make(START["grid 8"]))}
cu = STEP["sub3"](make(START["cube"]))
for a in "xyz":
    for s in "-+": out["cube, 3 times, half " + a + s] = edge(STEP["half " + a + s](cu))
out["sphere 32 x 16, half z-"] = edge(STEP["half z-"](make(START["uv 32x16"]))); out["C4 square, 5 times"] = edge(STEP["sub5"](make(START["plane"])))
print("GEN", [(k, len(v)) for k, v in sorted(out.items())]); np.savez("/w/bases.npz", names=np.array(sorted(out)), **{"b%d" % i: out[k] for i, k in enumerate(sorted(out))})
