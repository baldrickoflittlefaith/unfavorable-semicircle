"""Remesh's option "Remove Disconnected Pieces" on and off, for chart 3 as analysis/dual-faces/sheet.py gives it, at octree depth 8, scale 0.9, Smooth. In Blender 2.79b: blender -b --python pieces.py  (in a folder with chart3.npy; writes pieces-on.npy and pieces-off.npy, the middles of the squares)"""
import bpy, numpy as np
C = bpy.context; P = np.load("chart3.npy"); me = bpy.data.meshes.new("c"); me.from_pydata([tuple(map(float, p / 100)) for p in P.reshape(-1, 3)], [], [(r * 100 + c, r * 100 + c + 1, (r + 1) * 100 + c + 1, (r + 1) * 100 + c) for r in range(99) for c in range(99)])
o = bpy.data.objects.new("o", me); C.scene.objects.link(o); m = o.modifiers.new("r", "REMESH"); m.octree_depth = 8; m.mode = "SMOOTH"; m.scale = .9
for name, on in (("on", True), ("off", False)):
    m.use_remove_disconnected = on; C.scene.update(); q = o.to_mesh(C.scene, True, "PREVIEW"); V = np.zeros(3 * len(q.vertices), np.float32); q.vertices.foreach_get("co", V); F = np.zeros(len(q.loops), np.int32); q.loops.foreach_get("vertex_index", F); X = V.reshape(-1, 3)[F.reshape(-1, 4)].mean(1) * 100; np.save("pieces-%s.npy" % name, X); print("RESULT", name, len(X), flush=True)
