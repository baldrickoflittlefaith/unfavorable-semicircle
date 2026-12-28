"""pictures.py: genuine programs and icons for the controls. sections(file): parts of a Windows program; resources(file): the icons, cursors, bitmaps and fonts it lists, with places. Nothing is run, no text is read."""
import struct, glob, os, numpy as np
from PIL import Image
def sections(b):
    p = struct.unpack_from("<I", b, 60)[0]; n, o = struct.unpack_from("<H", b, p+6)[0], p+24+struct.unpack_from("<H", b, p+20)[0]; r = []
    for i in range(n): r.append((b[o+40*i:o+40*i+8].rstrip(b"\0").decode("latin1"),)+struct.unpack_from("<IIII", b, o+40*i+8))   # name, size, address, bytes in file, place in file
    return r
def resources(b):
    """(kind, place in the file, bytes, words on the form) for kinds 1 cursor, 2 bitmap, 3 icon, 7/8 font"""
    p = struct.unpack_from("<I", b, 60)[0]; m = struct.unpack_from("<H", b, p+24)[0]; d = p+24+(112 if m == 0x20b else 96)+16; va, _ = struct.unpack_from("<II", b, d)
    s = [x for x in sections(b) if x[2] <= va < x[2]+max(x[1], x[3])]
    if not va or not s: return []
    s = s[0]; base = va-s[2]+s[4]; out = []
    def walk(o, kind, depth):
        n = sum(struct.unpack_from("<HH", b, base+o+12))
        for i in range(n):
            k, q = struct.unpack_from("<II", b, base+o+16+8*i); kk = k if depth == 0 else kind
            if depth == 0 and kk not in (1, 2, 3, 7, 8): continue
            if q >> 31: walk(q & 0x7fffffff, kk, depth+1)
            else:
                a, l = struct.unpack_from("<II", b, base+q); a = a-s[2]+s[4]; h = b[a+(4 if kk == 1 else 0):][:16]
                f = "PNG" if h[:4] == b"\x89PNG" else "%d x %d, %d bits" % (struct.unpack_from("<i", h, 4)[0], abs(struct.unpack_from("<i", h, 8)[0])//(1 if kk == 2 else 2), struct.unpack_from("<H", h, 14)[0]) if kk in (1, 2, 3) and h[:4] in (b"\x28\0\0\0", b"\x6c\0\0\0", b"\x7c\0\0\0") else "other"
                out.append(({1: "cursor", 2: "bitmap", 3: "icon", 7: "font list", 8: "font"}[kk], a, l, f))
    try: walk(0, 0, 0)
    except struct.error: pass
    return out
def plain(f):
    """the bytes of a program without its resources, its table of moves and anything after its last part"""
    b = open(f, "rb").read(); return np.concatenate([np.frombuffer(b[s[4]:s[4]+s[3]], "u1") for s in sections(b) if s[0] not in (".rsrc", ".reloc") and s[3]])
def icons(size, theme="hicolor"):
    r = sorted(glob.glob("/usr/share/icons/hicolor/%dx%d/apps/*.png" % (size, size))) if theme == "hicolor" else sorted(glob.glob("/usr/share/icons/%s/**/*.png" % theme, recursive=True)); return [f for f in r if Image.open(f).size == (size, size)]
def stored(f, p):
    """an icon as a program stores it, last row first: 4 values blue green red solid; 3 blue green red, rows filled up to four; 2 five-six-five bits; 1 grey. Returns the bytes and the row length"""
    im = (f if isinstance(f, Image.Image) else Image.open(f)).convert("RGBA"); q = np.asarray(im)[::-1].astype(int); n = q.shape[1]
    if p == 0: return np.asarray(im.convert('RGB').quantize(256))[::-1].astype('u1').ravel(), n          # numbered colours
    if p == 4: return q[:, :, [2, 1, 0, 3]].astype("u1").ravel(), 4*n
    q = q[:, :, :3]*q[:, :, 3:]//255+(255-q[:, :, 3:])*3//4
    if p == 3: w = (3*n+3)//4*4; r = np.zeros((len(q), w), "u1"); r[:, :3*n] = q[:, :, ::-1].reshape(len(q), -1); return r.ravel(), w
    if p == 2: return ((q[:, :, 0] >> 3 << 11) | (q[:, :, 1] >> 2 << 5) | (q[:, :, 2] >> 3)).astype("<u2").view("u1").ravel(), 2*n
    return (q @ [299, 587, 114]//1000).astype("u1").ravel(), n
