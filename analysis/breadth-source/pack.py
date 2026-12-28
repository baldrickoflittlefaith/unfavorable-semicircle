"""All candidates in one folder.   nice PYTHON -B -I analysis/breadth-source/pack.py WORK TEXTURES PHOTOS > analysis/breadth-source/pack.txt
WORK/c/00000.npy: rows x columns x 3 (pictures, at most 2,048 a side) or n x 3 (lists); WORK/list.tsv: number, kind (p or l), group, name, width, height.  TEXTURES: work folder of analysis/brother-texture; PHOTOS: folder of public photographs."""
import sys, os, glob, io, csv, hashlib, warnings, collections, numpy as np; from PIL import Image; sys.path[:0] = [os.path.abspath("analysis/colour-text"), os.path.abspath("analysis/season15")]
warnings.simplefilter("ignore"); Image.MAX_IMAGE_PIXELS = 12000 * 12000; W, T, PH = sys.argv[1:4]; os.makedirs(W + "/c", exist_ok=True); L = []; seen = set(); skip = collections.Counter()
def add(kind, group, name, a, size=None):
    a = np.ascontiguousarray(a[..., :3], np.uint8); k = hashlib.sha256(a.tobytes() + str(a.shape).encode()).digest()
    if k in seen: skip["copy"] += 1; return
    if a.reshape(-1, 3).std(0).max() < 1: skip["flat"] += 1; return
    seen.add(k); w, h = size or (a.shape[1], a.shape[0]) if a.ndim == 3 else (0, len(a)); np.save(f"{W}/c/{len(L):05d}.npy", a); L.append((f"{len(L):05d}", kind, group, name, w, h))
def rgb(a): return np.repeat(a[..., :1], 3, 2) if a.shape[2] < 3 else a[..., :3]
def small(im):
    s = max(im.size) / 2048; im = im.convert("RGB"); return np.asarray(im if s <= 1 else im.resize((round(im.width / s), round(im.height / s)), Image.BOX))
from units import units
for v, u, a, miss, w in units():
    if "breadth-0" in v: a = a[293100:]; w = None
    if len(a) >= 32768: add("l", "own list", v + ", " + u, a)
    if w and len(a) // w >= 8:
        b = a[:len(a) // w * w].reshape(-1, w, 3); 
        if len(b) > 2048: [add("p", "own picture", f"{v}, {u}, rows from {i}", b[i:i + 2048]) for i in range(0, len(b), 1920)]
        else: add("p", "own picture", v + ", " + u, b)
for r in csv.DictReader(open(T + "/list.tsv"), delimiter="\t"):
    f = f"{T}/store/{r['number']}.npy"
    if os.path.exists(f): add("p", r["source"], r["name"], rgb(np.load(f)), (int(r["width"]), int(r["height"])))
def folder(group, files):
    for f in files:
        if "breadth" in f.lower(): skip["breadth"] += 1; continue
        try: im = Image.open(f); im.load()
        except Exception: skip["not a picture"] += 1; continue
        if min(im.size) < 32: skip["small"] += 1; continue
        add("p", group, os.path.relpath(f, "." if not f.startswith(PH) else PH), small(im), im.size)
folder("community wiki", sorted(glob.glob("sources/community-wiki/docs/**/*.*", recursive=True))); folder("season 15", sorted(glob.glob("analysis/season15/jpeg-recovery/results/*.png") + glob.glob("analysis/season15/kept/*.png") + glob.glob("analysis/season15/ue4/*.png"))); folder("public photograph", sorted(f for f in glob.glob(PH + "/*/*") if os.path.isfile(f)))
open(W + "/list.tsv", "w").write("number\tkind\tgroup\tname\twidth\theight\n" + "".join("\t".join(map(str, l)) + "\n" for l in L)); print(len(L), "candidates;", dict(collections.Counter(l[1] for l in L)), "left out:", dict(skip)); [print("  ", n, g) for g, n in collections.Counter(l[2] for l in L).most_common()]; print("1,024 wide:", sum(l[4] == 1024 for l in L))
