"""Pull the source pictures out of Unreal textures, and list every JPEG found (plain files and inside .uasset).
usage: textures.py OUT.pkl JPEGS.tsv DIR...     OUT: name, original size, picture reduced to 512 x 512 x channels (uint8).
Unreal keeps a small PNG preview first and the source art later (PNG, JPEG, or raw pixels). The largest picture is taken; previews (256 or less) only if there is nothing else are marked."""
import sys, os, re, io, glob, struct, pickle, collections, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import uemesh
cv2.setNumThreads(1); C = collections.Counter(); out = []; J = open(sys.argv[2], "w"); J.write("file\toffset\twidth\theight\tprogressive\tcolour_sampling\tbytes\n")


def jpg(b, i):
    """header of the JPEG at byte i: width, height, progressive, sampling, length to its end mark"""
    p = i + 2; w = h = 0; pr = None; sam = ""
    while p + 4 < len(b) and b[p] == 0xFF:
        m = b[p + 1]; n = struct.unpack_from(">H", b, p + 2)[0]
        if m in (0xC0, 0xC1, 0xC2): h, w = struct.unpack_from(">HH", b, p + 5); pr = m == 0xC2; sam = ",".join("%dx%d" % (b[p + 11 + 3 * k] >> 4, b[p + 11 + 3 * k] & 15) for k in range(b[p + 9]))
        if m == 0xDA: break
        p += 2 + n
    e = p
    while True:
        e = b.find(b"\xff", e + 1)
        if e < 0 or e + 1 >= len(b): e = len(b); break
        if b[e + 1] == 0xD9: e += 2; break
    return w, h, pr, sam, e - i


for d in sys.argv[3:]:
    for f in sorted(glob.glob(d + "/*")):
        b = open(f, "rb").read(); n = d.rstrip("/").split("/")[-1] + "/" + os.path.basename(f); best = []
        if len(b) < 900 and f.endswith(".uasset"): C["empty redirect"] += 1; continue
        parts = [b] + (list(uemesh.blobs(b)) if f.endswith(".uasset") else [])
        for p in parts:
            for m in re.finditer(rb"\xff\xd8\xff[\xe0\xe1\xdb\xee]", p):
                w, h, pr, sam, ln = jpg(p, m.start())
                if pr is not None: J.write(f"{n}\t{m.start()}\t{w}\t{h}\t{int(pr)}\t{sam}\t{ln}\n"); C["jpeg"] += 1
            for m in re.finditer(rb"\x89PNG\r\n\x1a\n|\xff\xd8\xff[\xe0\xe1\xdb\xee]", p):
                w, h = struct.unpack_from(">II", p, m.start() + 16) if p[m.start()] == 0x89 else jpg(p, m.start())[:2]
                if 0 < w <= 8192 and 0 < h <= 8192: best.append((w * h, w, h, p, m.start()))
        # a PNG inside a zlib block can show through in the outer file with block marks in it: try the unpacked copies first
        im = None
        for best in sorted(best[::-1], key=lambda x: -x[0])[:6]:
            im = cv2.imdecode(np.frombuffer(best[3][best[4]:], np.uint8), cv2.IMREAD_UNCHANGED)
            if im is not None: break
        if im is None: C["no picture"] += 1; print("none", n, len(b), [len(x) for x in parts[1:4]], file=sys.stderr); continue
        if im.dtype != np.uint8: im = (im >> 8).astype(np.uint8)
        k = "preview only" if best[1] <= 256 and best[2] <= 256 and f.endswith(".uasset") else "source"; C[k] += 1; C["%s, 1024x1024" % k] += best[1] == best[2] == 1024; C["%s, 512x512" % k] += best[1] == best[2] == 512
        im = cv2.resize(im, (512, 512), interpolation=cv2.INTER_AREA); out.append((n, best[1], best[2], k, im if im.ndim == 3 else im[..., None]))
pickle.dump(out, open(sys.argv[1], "wb")); print(dict(C))
