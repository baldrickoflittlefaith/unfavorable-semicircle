"""The real Blender's list for the square subdivided five times. env/bin/python -B analysis/stem-blender/order42.py WORK"""
import bpy, sys, numpy as np
me = bpy.data.meshes.new("p"); me.from_pydata([(-1, -1, 0), (1, -1, 0), (-1, 1, 0), (1, 1, 0)], [], [(0, 1, 3, 2)]); ob = bpy.data.objects.new("p", me); bpy.context.collection.objects.link(ob); m = ob.modifiers.new("s", "SUBSURF"); m.levels = 5
e = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); np.save(sys.argv[1] + "/plane42.npy", np.array([p.center[:] for p in e.polygons])); print(bpy.app.version_string, len(e.polygons), "limit surface", m.use_limit_surface)
