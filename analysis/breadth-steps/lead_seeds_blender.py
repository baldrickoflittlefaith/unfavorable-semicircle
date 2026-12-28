"""Second check: the chain with other seeds, one changed at a time; the one extra corner (E) is 113, none (-1) or another. Made from real_chain.py. The chain with Blender 2.79b's own tools, from an empty scene to the last Screw.   old.sh OLD WORK real_chain.py   (WORK: sides.npz) Leaves real.npz: the edges before the last turn"""
import bpy, bmesh, numpy as np
C = bpy.context; S = np.load("/w/sides.npz"); U = 20.99; X = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]

def say(t): return
def say_(t): print("RESULT %-52s corners %6d edges %6d faces %6d" % (t, len(o.data.vertices), len(o.data.edges), len(o.data.polygons)), flush=True)
def mod(t, **k):
    s = o.modifiers.new("m", t)
    for a, x in k.items(): setattr(s, a, x)
    bpy.ops.object.modifier_apply(modifier="m")
def rand(seed): bpy.ops.object.mode_set(mode="EDIT"); C.tool_settings.mesh_select_mode = (True, False, False); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.mesh.select_random(percent=50, seed=seed)
def end(): bpy.ops.object.mode_set(mode="OBJECT")
def kill(w): b = bmesh.new(); b.from_mesh(o.data); b.verts.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.verts[int(i)] for i in w], context=1); b.to_mesh(o.data)

def chain(A, B2, D, E=113):
    global o
    b = bmesh.new(); v = [b.verts.new(p) for p in X]; [b.faces.new([v[int(c)] for c in f]) for f in ["1320", "3762", "7546", "5104", "0264", "5731"]]; b.normal_update(); m = bpy.data.meshes.new("cube of 2.77"); b.to_mesh(m); o = bpy.data.objects.new("o", m); C.scene.objects.link(o); C.scene.objects.active = o; [setattr(x, "select", x == o) for x in C.scene.objects]
    mod("SUBSURF", levels=3); say("added cube of 2.77, Subdivision Surface 3"); rand(A); end()
    if E >= 0: o.data.vertices[E].select = True
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.delete(type="VERT"); end(); say("Select Random 50%, seed 1 (and corner 113), delete")
    mod("SOLIDIFY", thickness=5., thickness_clamp=float(S["c"])); say("Solidify, thickness 5, clamp %.4f" % S["c"]); mod("SCREW", axis="Z"); say("Screw Z, 16 steps"); mod("SCREW", axis="Y"); say("Screw Y, 16 steps")
    rand(B2); bpy.ops.mesh.delete(type="VERT"); end(); say("Select Random 50%, seed 2, delete"); rand(D); end(); f = float(S["f"])
    sel = [x for x in o.data.vertices if x.select]; c0 = np.mean([x.co for x in sel], 0) if bool(S["piv"]) else np.zeros(3)
    for x in sel: x.co = c0 + (np.array(x.co) - c0) * f
    say("Select Random 50%%, seed 4, scale %.4f" % f); p = np.array([x.co for x in o.data.vertices]) * U; w = np.zeros(len(p), bool)
    for B in S["box"]: w |= (p[:, 0] > B[0]) & (p[:, 0] < B[1]) & (p[:, 1] > B[2]) & (p[:, 1] < B[3])
    kill(np.flatnonzero(w)); say("four boxes deleted in the view along Z"); co = np.array([x.co for x in o.data.vertices]) * U; ed = np.array([x.vertices for x in o.data.edges]); np.savez("/w/lead-%d-%d-%d-%d.npz" % (A, B2, D, E), C=co[ed].astype("f4"))
    print('RESULT', A, B2, D, E, len(ed), flush=True); bpy.data.objects.remove(o, True)
for k in [(1,2,4)] + [(a,2,4) for a in (2,3,4,5,6,7,8)] + [(1,b,4) for b in (1,3,4,5,6,7,8)] + [(1,2,d) for d in (1,2,3,5,6,7,8)] + [(1,2,4,e) for e in (-1,20,60,112,114,200,300)]: chain(*k)
