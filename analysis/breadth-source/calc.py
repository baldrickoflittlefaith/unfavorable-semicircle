"""Patterns calculated by Blender's own texture code, added to the candidates.   nice BPYTHON -B analysis/breadth-source/calc.py WORK > analysis/breadth-source/calc.txt   (after pack.py; BPYTHON: a Python with bpy)
Each texture on three squares round or at the origin, at height 0: x and y from -1 to 1 and 0 to 1 (1,024 points a side), -2 to 2 (2,048 points)."""
import sys, numpy as np, bpy, time
W = sys.argv[1]; old = [l for l in open(W + "/list.tsv") if "\tcalculated\t" not in l]; open(W + "/list.tsv", "w").writelines(old); N = len(old) - 1; out = open(W + "/list.tsv", "a"); t0 = time.time(); n = 0
def add(name, a):
    global n
    if a.reshape(-1, 3).std(0).max() < 1: print("flat:", name); return
    np.save(f"{W}/c/{N + n:05d}.npy", a); out.write(f"{N + n:05d}\tp\tcalculated\t{name}\t{a.shape[1]}\t{a.shape[0]}\n"); n += 1
def plane(t, lo, hi, m):
    x = (lo + (hi - lo) * (np.arange(m) + .5) / m).tolist(); e = t.evaluate; a = np.array([[e((u, v, 0.))[:] for u in x] for v in reversed(x)], np.float32); return a
def put(kind, name, **kw):
    t = bpy.data.textures.new("t", kind)
    for k, v in kw.items(): setattr(t, k, v)
    for lo, hi, m in ((-1, 1, 1024), (0, 1, 1024), (-2, 2, 2048)):
        a = plane(t, lo, hi, m); c = a[..., :3] if a[..., :3].std() > 1e-6 else np.repeat(a[..., 3:], 3, 2); add(f"{name}, {lo} to {hi}", np.clip(np.rint(c * 255), 0, 255).astype(np.uint8))
    bpy.data.textures.remove(t)
B = ["BLENDER_ORIGINAL", "ORIGINAL_PERLIN", "IMPROVED_PERLIN", "VORONOI_F1", "VORONOI_F2", "VORONOI_F3", "VORONOI_F4", "VORONOI_F2_F1", "VORONOI_CRACKLE", "CELL_NOISE"]
for b in B:
    for q in ("SOFT_NOISE", "HARD_NOISE"): put("CLOUDS", f"clouds {b} {q}", noise_basis=b, noise_type=q)
for d in (0, 1, 4, 6): put("CLOUDS", f"clouds, depth {d}", noise_depth=d)
for s in (.1, .5, 1.): put("CLOUDS", f"clouds, size {s}", noise_scale=s)
put("CLOUDS", "clouds in colour", cloud_type="COLOR")
for w in ("BANDS", "RINGS", "BANDNOISE", "RINGNOISE"):
    for f in ("SIN", "SAW", "TRI"): put("WOOD", f"wood {w} {f}", wood_type=w, noise_basis_2=f)
for w in ("SOFT", "SHARP", "SHARPER"):
    for f in ("SIN", "SAW", "TRI"): put("MARBLE", f"marble {w} {f}", marble_type=w, noise_basis_2=f)
for d in (0, 1, 2, 3, 4, 5, 6, 8, 10): put("MAGIC", f"magic, depth {d}", noise_depth=d)
for w in ("MULTIFRACTAL", "RIDGED_MULTIFRACTAL", "HYBRID_MULTIFRACTAL", "FBM", "HETERO_TERRAIN"): put("MUSGRAVE", f"musgrave {w}", musgrave_type=w)
for w in ("INTENSITY", "POSITION", "POSITION_OUTLINE", "POSITION_OUTLINE_INTENSITY"): put("VORONOI", f"voronoi {w}", color_mode=w)
for w in ("DISTANCE_SQUARED", "MANHATTAN", "CHEBYCHEV"): put("VORONOI", f"voronoi {w}", distance_metric=w)
for w in ("PLASTIC", "WALL_IN", "WALL_OUT"): put("STUCCI", f"stucci {w}", stucci_type=w)
for b in B: put("DISTORTED_NOISE", f"distorted noise {b}", noise_basis=b)
for w in ("LINEAR", "QUADRATIC", "EASING", "DIAGONAL", "SPHERICAL", "QUADRATIC_SPHERE", "RADIAL"): put("BLEND", f"blend {w}", progression=w)
for g in ("UV_GRID", "COLOR_GRID"):
    for w, h in ((1024, 1024), (1024, 128), (1024, 512), (2048, 2048)): i = bpy.data.images.new("g", w, h); i.generated_type = g; add(f"new image {g} {w} x {h}", np.rint(np.array(i.pixels[:], np.float32).reshape(h, w, 4)[::-1, :, :3] * 255).astype(np.uint8))
rng = np.random.default_rng(7)
for s in range(4):                                                     # plasma by halving squares, our own: depends on the seed, so it can only show what a likeness by luck is
    a = rng.random((3, 3, 3)); k = .5
    while a.shape[0] < 1025: b = np.zeros((2 * len(a) - 1,) * 2 + (3,)); b[::2, ::2] = a; b[1::2, ::2] = (a[1:] + a[:-1]) / 2; b[:, 1::2] = (b[:, :-1:2] + b[:, 2::2]) / 2; z = np.ones(b.shape[:2], bool); z[::2, ::2] = 0; b[z] += k * (rng.random((z.sum(), 3)) - .5); a = b; k *= .5
    add(f"plasma by this project, seed {s}", np.clip(np.rint(255 * (a - a.min()) / np.ptp(a)), 0, 255).astype(np.uint8)[:1024, :1024])
out.close(); print(n, "calculated patterns, Blender", bpy.app.version_string, "-", round(time.time() - t0), "s")
