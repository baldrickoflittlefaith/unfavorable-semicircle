"""Read every picture in the archives and Unreal files, without unpacking anything to disk, and store it for the search.
python -B -I pack.py OUT_DIR LIST.tsv OLD_TEX.pkl STARTER_DIR ARCHIVE...     OUT_DIR gets one .npy per picture (height, width, channels, at most 2048 a side), named by number.
LIST: number, source, name in the source, width, height, channels, sha256 of the picture's bytes, date in the archive.  Pictures under 128 a side or longer than 2 to 1 are left out, copies once only."""
import sys, os, io, re, glob, struct, zlib, tarfile, zipfile, hashlib, pickle, time, warnings; import numpy as np; from PIL import Image
warnings.simplefilter("ignore"); Image.MAX_IMAGE_PIXELS = 9000 * 9000; out, lst, old, st = sys.argv[1:5]; os.makedirs(out, exist_ok=True); seen = set(); L = []; skipped = {}
def skip(w): skipped[w] = skipped.get(w, 0) + 1
def arr(im):
    if im.mode in ("P", "1", "LA", "CMYK", "PA"): im = im.convert("RGBA" if im.mode in ("P", "LA", "PA") else "RGB")
    a = np.asarray(im)
    if a.dtype != np.uint8: a = a.astype(np.float64); lo, hi = a.min(), a.max(); a = ((a - lo) / max(hi - lo, 1e-9) * 255).round().astype(np.uint8) if hi > 255 or lo < 0 else a.astype(np.uint8)
    return a[..., None] if a.ndim == 2 else a
def small(a):
    s = max(a.shape[:2]) / 2048
    if s <= 1: return a
    n = (round(a.shape[1] / s), round(a.shape[0] / s)); return np.stack([np.asarray(Image.fromarray(a[..., c]).resize(n, Image.BOX)) for c in range(a.shape[2])], 2)
def add(src, name, a, size, sha, date):
    if min(size) < 128: return skip("small")
    if max(size) > 2 * min(size): return skip("long")
    k = hashlib.sha256(a.tobytes()).digest()
    if k in seen: return skip("copy")
    if a.std() < 1: return skip("flat")
    seen.add(k); i = len(L); np.save(f"{out}/{i:05d}.npy", small(a)); L.append((f"{i:05d}", src, name, size[0], size[1], a.shape[2], sha, date))
def picture(src, name, b, date=""):
    try:
        if name.lower().endswith(".pat"):
            h, v, w, hh, d, m = struct.unpack(">6I", b[:24]); assert m == 0x47504154; a = np.frombuffer(b, np.uint8, w * hh * d, h).reshape(hh, w, d)
        else: a = arr(Image.open(io.BytesIO(b)))
    except Exception: return skip("unreadable " + name.split(".")[-1].lower()[:5])
    add(src, name, a, (a.shape[1], a.shape[0]), hashlib.sha256(b).hexdigest(), date)
TAG = b"\xc1\x83\x2a\x9e\0\0\0\0"
def blobs(b):
    i = b.find(TAG, 32)
    while i >= 0:
        try:
            bs, cs, us = struct.unpack_from("<3q", b, i + 8)
            if 0 < us < 1 << 28 and 0 < bs <= 1 << 22:
                n = -(-us // bs); t = struct.unpack_from("<%dq" % (2 * n), b, i + 32); p = i + 32 + 16 * n; o = []
                for k in range(n): o.append(zlib.decompress(b[p:p + t[2 * k]])); p += t[2 * k]
                yield b"".join(o)
        except Exception: pass
        i = b.find(TAG, i + 4)
def unreal(src, name, b):
    c = []; h = hashlib.sha256(b).hexdigest()
    for p in list(blobs(b)) + [b]:
        for m in re.finditer(rb"\x89PNG\r\n\x1a\n|\xff\xd8\xff[\xe0\xe1\xdb\xee]", p):
            try: im = Image.open(io.BytesIO(p[m.start():])); c.append((im.size[0] * im.size[1], len(c), im))
            except Exception: pass
    for _, _, im in sorted(c, key=lambda t: (-t[0], t[1]))[:6]:
        try: a = arr(im)
        except Exception: continue
        if name.lower().startswith("preview"): return
        return add(src, name, a, im.size, h, "")
    # uncompressed source art: a square block of 4 bytes a point
    for p in blobs(b):
        for n in (4096, 2048, 1024, 512, 256):
            for d in (4, 1):
                if len(p) == n * n * d or (len(p) > n * n * d and abs(len(p) - n * n * d * 4 / 3) < 64):
                    a = np.frombuffer(p, np.uint8, n * n * d).reshape(n, n, d); return add(src, name + " (raw)", a[..., [2, 1, 0, 3]] if d == 4 else a, (n, n), h, "")
    skip("unreal, no picture"); print("no picture:", name, len(b))
for f in sorted(glob.glob(st + "/*.uasset")): unreal("unreal-starter-content", os.path.basename(f)[13:], open(f, "rb").read())
EXT = (".jpg", ".jpeg", ".png", ".tga", ".bmp", ".tif", ".tiff", ".gif", ".dds", ".pat", ".webp")
for p in sys.argv[5:]:
    src = os.path.basename(os.path.dirname(p)); n0 = len(L)
    if p.endswith("zip"):
        z = zipfile.ZipFile(p)
        for i in z.infolist():
            if i.filename.lower().endswith(EXT) and "__MACOSX" not in i.filename and i.file_size < 3e8: picture(src, i.filename, z.read(i), "%d-%02d-%02d" % i.date_time[:3])
    else:
        with tarfile.open(p) as t:
            for i in t:
                if i.isfile() and i.name.lower().endswith(EXT) and i.size < 3e8: picture(src, i.name.split("/", 1)[-1], t.extractfile(i).read(), time.strftime("%Y-%m-%d", time.gmtime(i.mtime)))
    print(src, len(L) - n0)
D = pickle.load(open(old, "rb")); have = {l[2].split(" (raw)")[0] for l in L if l[1] == "unreal-starter-content"}
for n, w, h, k, a in D:
    d, f = n.split("/")
    if k != "source" or (d == "starter-tex" and f[13:] in have): continue
    a = a[..., [2, 1, 0] + list(range(3, a.shape[2]))] if a.shape[2] >= 3 else a; add("public-projects-" + d + " (512 copy)", f, a, (w, h) if min(w, h) >= 128 else (1, 1), "", "")
open(lst, "w").write("number\tsource\tname\twidth\theight\tchannels\tsha256_of_file\tdate_in_archive\n" + "".join("\t".join(map(str, l)) + "\n" for l in L)); print(len(L), skipped)
import collections; print(collections.Counter(l[1] for l in L))
