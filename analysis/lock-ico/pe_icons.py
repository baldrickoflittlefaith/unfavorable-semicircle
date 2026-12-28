"""Lists the icons stored in Windows programs, read as data and never run, and writes each group as an icon file.
  python3 -I -B analysis/lock-ico/pe_icons.py OUTFOLDER PROGRAM ..."""
import sys, struct, hashlib, os
def icons(d):
    pe = struct.unpack_from("<I", d, 60)[0]; assert d[pe:pe + 4] == b"PE\0\0"; ns, = struct.unpack_from("<H", d, pe + 6); os_, = struct.unpack_from("<H", d, pe + 20); magic, = struct.unpack_from("<H", d, pe + 24)
    rva, _ = struct.unpack_from("<II", d, pe + 24 + (96 if magic == 0x10b else 112) + 16); secs = [struct.unpack_from("<8sIIII", d, pe + 24 + os_ + 40 * i) for i in range(ns)]
    def raw(r):
        for n, vs, va, rs, rp in secs:
            if va <= r < va + max(vs, rs): return r - va + rp
    if not rva: return [], {}
    base = raw(rva)
    def walk(o, path, depth=0):
        if depth > 3: return
        a, b = struct.unpack_from("<HH", d, base + o + 12)
        for i in range(min(a + b, 5000)):
            k, v = struct.unpack_from("<II", d, base + o + 16 + 8 * i)
            if v >> 31: yield from walk(v & 0x7fffffff, path + (k,), depth + 1)
            else: r, s = struct.unpack_from("<II", d, base + v); yield path + (k,), raw(r), s
    L = list(walk(0, ())); ic = {p[1]: (o, s) for p, o, s in L if p[0] == 3}; return [(p, o, s) for p, o, s in L if p[0] == 14], ic
if __name__ == "__main__":
    for f in sys.argv[2:]:
        d = open(f, "rb").read(); tag = "-".join(f.split("/")[-2:]); print("PROGRAM", tag, len(d), hashlib.sha1(d).hexdigest())
        try: G, ic = icons(d)
        except Exception as e: print("  not readable:", type(e).__name__, e); continue
        for p, o, s in G:
            n, = struct.unpack_from("<H", d, o + 4); head = b""; body = b""; note = []
            for i in range(n):
                w, h, c, r, pl, bi, sz, idn = struct.unpack_from("<BBBBHHIH", d, o + 6 + 14 * i); q, z = ic[idn]; head += struct.pack("<BBBBHHII", w, h, c, r, pl, bi, z, 6 + 16 * n + len(body)); body += d[q:q + z]; note.append(f"{w or 256}:{bi}:{'PNG' if d[q:q+4] == bytes([137]) + b'PNG' else 'raw'}@{q}+{z}")
            out = os.path.join(sys.argv[1], f"{tag}-{p[1] & 0xffff}.ico"); open(out, "wb").write(struct.pack("<HHH", 0, 1, n) + head + body); print("  group", p[1] & 0xffff, "|", " ".join(note))
