"""Chart 3 through Remesh of Blender 2.79b with "Remove Disconnected Pieces" off (Smooth and Blocks) and on (Smooth).  Run by remesh.sh; reads NAME-chart.npy, writes NAME-mesh.npz"""
import bpy, sys, numpy as np
for name in sys.argv[sys.argv.index("--") + 1:]:
    P = np.load(name + "-chart.npy"); me = bpy.data.meshes.new("c"); me.from_pydata([tuple(map(float, p / 100)) for p in P.reshape(-1, 3)], [], [(r * 100 + c, r * 100 + c + 1, (r + 1) * 100 + c + 1, (r + 1) * 100 + c) for r in range(99) for c in range(99)]); out = {}
    for key, mode, on in (("S", "SMOOTH", False), ("B", "BLOCKS", False), ("K", "SMOOTH", True)):
        o = bpy.data.objects.new("o", me); bpy.context.scene.objects.link(o); m = o.modifiers.new("r", "REMESH"); m.octree_depth = 8; m.mode = mode; m.scale = .9; m.use_remove_disconnected = on; bpy.context.scene.update(); q = o.to_mesh(bpy.context.scene, True, "PREVIEW")
        V = np.zeros(3 * len(q.vertices), np.float32); q.vertices.foreach_get("co", V); F = np.zeros(len(q.loops), np.int32); q.loops.foreach_get("vertex_index", F); out[key + "V"] = V.reshape(-1, 3) * 100; out[key + "F"] = F.reshape(-1, 4); bpy.data.objects.remove(o, True); bpy.data.meshes.remove(q)
    np.savez(name + "-mesh.npz", **out); print("RESULT", name, len(out["SF"]), "squares with the option off,", len(out["KF"]), "with it on", flush=True)
