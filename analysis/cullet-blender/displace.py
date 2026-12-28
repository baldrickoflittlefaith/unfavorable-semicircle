"""Displace with Blender's own textures at their defaults on CULLET's smooth surface. env/bin/python -B displace.py prep.npz OUTDIR UNIT TARGET"""
import bpy, sys, numpy as np
D = np.load(sys.argv[1]); P, F = D["P"], D["F"]; unit, target = float(sys.argv[3]), float(sys.argv[4]); me = bpy.data.meshes.new("m"); me.from_pydata((P / unit).tolist(), [], F.tolist()); ob = bpy.data.objects.new("o", me); bpy.context.collection.objects.link(ob)
for ty in ("CLOUDS", "MARBLE", "WOOD", "MAGIC", "STUCCI", "VORONOI", "MUSGRAVE", "DISTORTED_NOISE", "NOISE", "BLEND"):
    try: tx = bpy.data.textures.new(ty, ty)
    except TypeError as e: print(ty, "not there"); continue
    m = ob.modifiers.new("d", "DISPLACE"); m.texture = tx; m.strength = 1; m.mid_level = .5; m.direction = "NORMAL"; m.texture_coords = "LOCAL"
    def go(): bpy.context.view_layer.update(); e = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); a = np.empty(len(P) * 3, np.float32); e.vertices.foreach_get("co", a); return a.reshape(-1, 3) * unit
    d = go() - P; s = np.sqrt((d ** 2).sum(1)); a = (d * D["n"]).sum(1); m.strength = target / a.std(); np.save("%s/%s.npy" % (sys.argv[2], ty), go()); print(ty, "strength %.3f units" % m.strength); ob.modifiers.clear()
