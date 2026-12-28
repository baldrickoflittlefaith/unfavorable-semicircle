"""J1, J2: more objects, made as in made.py.   old.sh OLD WORK seeds.py   -> near.npz, shapes.npz, seeds-0.npz to seeds-3.npz"""
import sys; sys.path.insert(0, "/s"); from made import *; import time
TH = (.1, .2, .35, .5, .7, .9, 1.1, 1.41, 1.7, 2., 2.5, 3.)
def chain(b0, tag, ths, row, bits, kk=4, only=None):
    for t in ths:
        e = b0
        for k in range(1, kk + 1):
            e = run(e, [("SOLIDIFY", dict(thickness=t))])
            if len(e.polygons) > 40000 or not len(e.polygons): break
            if only and k != only: continue
            n, g = state(e); row.append(tuple(tag) + (t, k, n)); bits.append(np.packbits(g.astype(bool).ravel()))
    for m in list(D.meshes):
        if m.users == 0: D.meshes.remove(m)
def save(nm, row, bits): np.savez_compressed("/w/%s.npz" % nm, row=np.array(row, float), bits=np.array(bits)); print("RESULT", nm, len(row), round(time.time() - T0), "s", flush=True)
T0 = time.time(); row, bits = [], []; chain(base(1, 3, 13), (1, 3, 13), [.65 + .01 * i for i in range(11)] + [.6, .8, .5, .9], row, bits, 2, 2)
for sd in range(4, 14): chain(base(1, 3, 10 + sd), (1, 3, 10 + sd), [.7], row, bits, 2, 2)
save("near", row, bits); row, bits = [], []; P = bpy.ops.mesh
def cutdown(full, th):
    m = full.copy()
    if th < 0: return m
    if th < 10: b = bmesh.new(); b.from_mesh(m); ax, s = th // 2, 1 - 2 * (th % 2); bmesh.ops.delete(b, geom=[f for f in b.faces if f.calc_center_median()[ax] * s > 0], context=5); b.to_mesh(m); return m
    o = D.objects.new("o", m); C.scene.objects.link(o); C.scene.objects.active = o; o.select = True; bpy.ops.object.mode_set(mode="EDIT"); C.tool_settings.mesh_select_mode = (True, False, False); P.select_all(action="DESELECT"); P.select_random(percent=50, seed=th - 10); P.delete(type="VERT"); bpy.ops.object.mode_set(mode="OBJECT"); D.objects.remove(o, True); return m
for i, f in enumerate((lambda: P.primitive_uv_sphere_add(), lambda: P.primitive_ico_sphere_add(subdivisions=2), lambda: P.primitive_ico_sphere_add(subdivisions=3), lambda: P.primitive_ico_sphere_add(subdivisions=4), lambda: P.primitive_monkey_add())):
    f(); full = C.object.data.copy(); full.use_fake_user = True; D.objects.remove(C.object, True)
    for th in [-1] + list(range(6)) + list(range(10, 20)): chain(cutdown(full, th), (10 + i, 0, th), TH, row, bits)
save("shapes", row, bits)
for j, (l, lv) in enumerate(((0, 2), (1, 2), (0, 3), (1, 3))):
    row, bits = [], []
    for sd in range(101): chain(base(l, lv, 10 + sd), (l, lv, 10 + sd), TH, row, bits)
    save("seeds-%d" % j, row, bits)
