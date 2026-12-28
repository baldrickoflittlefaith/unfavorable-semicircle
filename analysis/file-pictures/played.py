"""played.py SILVERLIGHT_DIR LIBCEF QT5WEBKIT JFXWEBKIT HPS.tsv HP.tsv OUT.pkl > played.txt : route A. Which bytes of the genuine files are played, and do the pictures those files store lie among them? Prints places, sizes and forms only."""
import sys, re, os, csv, struct, pickle, numpy as np
from pictures import resources, sections
SL, CEF, QT, JFX, HPS, HP, OUT = sys.argv[1:8]; A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = []            # (video, file, from, to)
for l in open(A+"/brine-cef/line.txt"):
    m = re.match(r"BRINE +(\d+) \| +(\d+) to +(\d+) .*?= (\w+) +(\d+) to +(\d+)", l)
    if m: R.append(("BRINE", m[4], int(m[5]), int(m[6])))
for l in open(A+"/mnat-files/cover.txt"):
    m = re.search(r"bytes (\d+) to (\d+)$", l.strip())
    if m: R.append(("BRILL 49999", "jfxwebkit", int(m[1]), int(m[2])))
C = {"forwards": 0, "backwards": 0}
for f, n in ((HPS, 1024), (HP, 8192)):
    for r in csv.reader(open(f), delimiter="\t"):
        if r[4] == "1": R.append(("BROAD", r[1], int(float(r[2])), int(float(r[2]))+n))
path = {"libcef": CEF, "Qt5WebKit": QT, "jfxwebkit": JFX}; G = {}
def sizes(b):
    """headers of uncompressed pictures: BMP files, and bitmap headers without a file header (as in icons): (place, bytes, width, height, bits)"""
    o = []
    for m in re.finditer(rb"BM....\0\0\0\0....\x28\0\0\0", b, re.S):
        a = m.start(); w, h, pl, bi, co = struct.unpack_from("<iiHHI", b, a+18)
        if 0 < w < 8193 and 0 < abs(h) < 8193 and pl == 1 and bi in (1, 4, 8, 16, 24, 32) and co in (0, 3): o.append(("BMP file", a, 54+(w*bi+31)//32*4*abs(h), "%d x %d, %d bits" % (w, abs(h), bi)))
    for m in re.finditer(rb"\x28\0\0\0", b):
        a = m.start()
        if a+40 > len(b): continue
        w, h, pl, bi, co = struct.unpack_from("<iiHHI", b, a+4)
        if 0 < w < 8193 and 0 < abs(h) < 8193 and pl == 1 and bi in (1, 4, 8, 16, 24, 32) and co in (0, 3): o.append(("bitmap header", a, 40+(w*bi+31)//32*4*abs(h), "%d x %d, %d bits" % (w, abs(h), bi)))
    for m in re.finditer(rb"\0\0\x01\0([\x01-\x20])\0[\s\S]{2}[\0\x02\x10]\0[\0\x01]\0[\x01\x04\x08\x10\x18\x20]\0", b):
        o.append(("icon list", m.start(), 6+16*m[1][0], "%d sizes" % m[1][0]))
    for m in re.finditer(rb"DDS \x7c\0\0\0", b): h, w = struct.unpack_from("<II", b, m.start()+12); o.append(("DDS", m.start(), 128, "%d x %d" % (w, h)))
    return o
def packed(b): return {k: [m.start() for m in re.finditer(p, b)] for k, p in (("PNG", rb"\x89PNG\r\n\x1a\n"), ("GIF", rb"GIF8[79]a"), ("JPEG", rb"\xff\xd8\xff[\xe0\xe1\xdb]"))}
seen = {}
for v, f, a, z in R:
    if f not in G:
        p = path.get(f) or next((q for q in (SL+"/all/"+f, SL+"/"+f) if os.path.isfile(q)), None); G[f] = open(p, "rb").read() if p else None
        if p is None: print("not held:", f)
    if G[f] is not None: seen.setdefault((v, f), np.zeros(len(G[f]), bool))[max(a, 0):z] = True
for (v, f), s in sorted(seen.items(), key=lambda q: (q[0][0], -q[1].sum())):
    b = G[f]; r = resources(b) if b[:2] == b"MZ" else []; h = sizes(b); in_ = lambda a, l: float(s[a:a+l].mean()) if l else 0.
    if s.sum() < 20000 and not any(in_(x[1], x[2]) > 0 for x in r+h): continue
    pk = {k: (len(q), sum(bool(s[a]) for a in q)) for k, q in packed(b).items()}; sec = [(n, int(s[o:o+l].sum())) for n, _, _, l, o in sections(b) if l and s[o:o+l].any()] if b[:2] == b"MZ" else []
    print("%s | %s, %d bytes, %d of them played | played bytes by part: %s\n    listed resources: %s; uncompressed ones played (whole or part): %s\n    headers of uncompressed pictures outside that list: %d, played: %s\n    headers of compressed pictures (all, played): %s" % (v, f, len(b), s.sum(), sec, {k: sum(x[0] == k for x in r) for k in ("icon", "cursor", "bitmap", "font") if any(x[0] == k for x in r)} or "none", [(x[0], x[1], x[3], "%.0f%%" % (100*in_(x[1], x[2]))) for x in r if x[3] not in ("PNG",) and in_(x[1], x[2]) > 0] or "none",
        len([x for x in h if not any(q[1] <= x[1] < q[1]+q[2] for q in r)]), [(x[0], x[1], x[3], "%.0f%%" % (100*in_(x[1], x[2]))) for x in h if in_(x[1], x[2]) > 0 and not any(q[1] <= x[1] < q[1]+q[2] for q in r)] or "none", pk), flush=True)
pickle.dump({k: np.packbits(s) for k, s in seen.items()}, open(OUT, "wb"))
