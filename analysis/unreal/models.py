"""Read every downloaded model into 9,000 evenly spread surface points. usage: models.py OUT.pkl LIST.tsv DIR...
.uasset with uemesh.py, the rest with trimesh; archives are opened in memory. Models under 12 triangles or with no size are left out; identical shapes are kept once."""
import struct, zlib, sys, os, io, glob, pickle, hashlib, zipfile, tarfile, gzip, collections, warnings, logging, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); warnings.filterwarnings("ignore"); logging.disable(50)
import trimesh, uemesh
from shape import even
rng = np.random.default_rng(1); C = collections.Counter(); out = []; seen = {}; S = open(sys.argv[2], "w"); S.write("model\tresult\tpoints\ttriangles\n")


def surface(V, F, n=60000):
    if F is None or not len(F): return V if len(V) >= 200 else None
    T = V[F]; a = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1)
    if not np.isfinite(a).all() or a.sum() <= 0: return None
    i = rng.choice(len(F), n, p=a / a.sum()); u, v = rng.random((2, n)); f = u + v > 1; u[f], v[f] = 1 - u[f], 1 - v[f]; T = T[i]; return T[:, 0] + u[:, None] * (T[:, 1] - T[:, 0]) + v[:, None] * (T[:, 2] - T[:, 0])


def add(name, V, F):
    if V is None or len(V) < 4 or not np.isfinite(V).all() or (F is not None and len(F) < 12): C["too simple"] += 1; S.write(f"{name}\ttoo simple\t{0 if V is None else len(V)}\t{0 if F is None else len(F)}\n"); return
    h = hashlib.md5(np.round((V - V.min(0)) / max(np.ptp(V, 0).max(), 1e-9), 4).tobytes()).hexdigest()
    if h in seen: C["same shape again"] += 1; S.write(f"{name}\tsame as {seen[h]}\t{len(V)}\t{0 if F is None else len(F)}\n"); return
    P = surface(V, F)
    if P is None or np.ptp(P, 0).max() <= 0: C["no surface"] += 1; S.write(f"{name}\tno surface\t{len(V)}\t0\n"); return
    seen[h] = name; out.append((name, even(P).astype("f4"))); C["used"] += 1; S.write(f"{name}\tused\t{len(V)}\t{0 if F is None else len(F)}\n")


def fbx(b):
    """Binary FBX: every "Vertices" list with the "PolygonVertexIndex" list that follows it, joined. Object placement is ignored."""
    def arr(p, t, k):
        if b[p:p + 1] != t: return None
        n, z, c = struct.unpack_from("<3I", b, p + 1); d = b[p + 13:p + 13 + (c if z else n * k)]; return np.frombuffer(zlib.decompress(d) if z else d, "<f8" if k == 8 else "<i4")
    V, F, o, i = [], [], 0, b.find(b"\x08Vertices")
    while i >= 0:
        v = arr(i + 9, b"d", 8); j = b.find(b"\x12PolygonVertexIndex", i); f = arr(j + 19, b"i", 4) if j > 0 else None
        if v is not None and f is not None and len(v) % 3 == 0:
            poly = []
            for x in f.tolist():
                poly.append(x if x >= 0 else ~x)
                if x < 0: F += [(o + poly[0], o + poly[k], o + poly[k + 1]) for k in range(1, len(poly) - 1)]; poly = []
            V.append(v.reshape(-1, 3)); o += len(v) // 3
        i = b.find(b"\x08Vertices", i + 9)
    return (np.concatenate(V), np.array(F)) if V else (None, None)


def tri(name, b, ext):
    try:
        m = trimesh.load(io.BytesIO(b), file_type=ext, process=False, force="mesh", skip_materials=True) if ext in ("obj",) else trimesh.load(io.BytesIO(b), file_type=ext, process=False, force="mesh")
        V = np.asarray(m.vertices, float); F = np.asarray(m.faces) if hasattr(m, "faces") else None; add(name, V, F if F is not None and len(F) else None)
    except Exception as e: C["unreadable"] += 1; S.write(f"{name}\tunreadable {type(e).__name__} {str(e)[:50]!r}\t0\t0\n")


OKX = ("obj", "stl", "ply", "off", "glb")
for d in sys.argv[3:]:
    for f in sorted(glob.glob(d + "/*")):
        n = d.rstrip("/").split("/")[-1] + "/" + os.path.basename(f); e = f.lower().rsplit(".", 1)[-1]
        if e == "uasset":
            try: k, m = uemesh.read(f)
            except Exception as x: k, m = "none", None
            if m is None: C["no mesh inside"] += 1; S.write(f"{n}\tno mesh inside\t0\t0\n")
            else: add(n, *m)
        elif e in OKX and ".cpp.obj" not in f: tri(n, open(f, "rb").read(), e)
        elif e == "fbx":
            try: v, t = fbx(open(f, "rb").read())
            except Exception: v = None
            if v is None: C["fbx not read"] += 1; S.write(f"{n}\tfbx not read\t0\t0\n")
            else: add(n, v, t)
        elif e == "zip":
            z = zipfile.ZipFile(f)
            for i in z.infolist():
                x = i.filename.lower().rsplit(".", 1)[-1]
                if x in OKX and i.file_size < 3e8 and "__MACOSX" not in i.filename: tri(n + "!" + i.filename, z.read(i), x)
        elif f.endswith(".tar.gz"):
            for i in (t := tarfile.open(f)):
                x = i.name.lower().rsplit(".", 1)[-1]
                if i.isfile() and x in OKX and i.size < 3e8 and "/." not in i.name: tri(n + "!" + i.name, t.extractfile(i).read(), x)
        elif e == "gz": tri(n, gzip.open(f).read(), f.lower().rsplit(".", 2)[-2])
        else: C["type not read"] += 1; S.write(f"{n}\ttype not read\t0\t0\n")
pickle.dump(out, open(sys.argv[1], "wb")); print(dict(C))
