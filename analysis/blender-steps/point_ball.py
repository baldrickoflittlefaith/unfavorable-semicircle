"""P6, P7: a rough ball of ours through 2.79b's own Remesh at depth 6.   old.sh OLD WORK point_ball.py   -> ball.npz (face middles in list order, in boxes), and which faces Select Random 50% and 10%, seed 1, takes"""
import bpy, numpy as np
C = bpy.context; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6, size=1.); o = C.object; r = np.random.RandomState(3); v = np.array([x.co for x in o.data.vertices]); W = r.normal(size=(60, 3)) * 5; ph = r.uniform(0, 6.28, 60); f = np.cos(v @ W.T + ph).sum(1) / 5.5
for x, p, k in zip(o.data.vertices, v, f): x.co = p * (1 + .12 * k)
v = np.array([x.co for x in o.data.vertices]); lo, hi = v.min(0), v.max(0); s = (hi - lo).max() / .9; c = (lo + hi) / 2 - s / 2; m = o.modifiers.new("m", "REMESH"); m.mode = "SMOOTH"; m.octree_depth = 6; m.scale = .9; bpy.ops.object.modifier_apply(modifier="m")
q = (np.array([p.center for p in o.data.polygons]) - c) / s * 64; out = dict(q=q); print("RESULT faces", len(q))
C.tool_settings.mesh_select_mode = (False, False, True)
for pc in (50, 10): bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.mesh.select_random(percent=pc, seed=1); bpy.ops.object.mode_set(mode="OBJECT"); out["sel%d" % pc] = np.array([p.select for p in o.data.polygons])
np.savez("/w/ball.npz", **out)
