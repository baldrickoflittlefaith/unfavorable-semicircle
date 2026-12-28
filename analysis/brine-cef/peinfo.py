"""peinfo.py FILE...: size, SHA-256, link time, 32 or 64 bits, sections, file version, whether signed. Nothing else is read out of the file (no paths, no names). python3 -I"""
import sys, struct, hashlib, re, datetime
for f in sys.argv[1:]:
    b = open(f, "rb").read(); p = struct.unpack_from("<I", b, 60)[0]; m, n, t = struct.unpack_from("<HHI", b, p+4); mg = struct.unpack_from("<H", b, p+24)[0]; o = p+24+struct.unpack_from("<H", b, p+20)[0]
    v = re.search(b"F\0i\0l\0e\0V\0e\0r\0s\0i\0o\0n\0\0\0(?:\0\0)?((?:[0-9a-g.]\0){3,60})", b); sg = struct.unpack_from("<II", b, p+24+(112 if mg == 0x20b else 96)+32)
    print("/".join(f.split("/")[-4:]), len(b), hashlib.sha256(b).hexdigest(), "64-bit" if m == 0x8664 else "32-bit" if m == 0x14c else hex(m), "linked", datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"), "version", v[1].decode("utf-16le") if v else "?", "signature bytes", sg[1])
    print("  sections (name, place in file, bytes):", [(b[o+40*i:o+40*i+8].rstrip(b"\0").decode("latin1"), *struct.unpack_from("<II", b, o+40*i+16)[::-1]) for i in range(n)])
