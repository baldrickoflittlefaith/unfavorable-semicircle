"""who_stamps.py FOLDER... : in every signed Windows program below the folders, who made it (Microsoft's own signing certificate or another) and whose time stamp it carries. Reads the signature block by its place in the header; runs nothing. Counts different signature blocks once."""
import sys, os, struct, hashlib, collections
C = collections.Counter(); seen = set(); odd = []
for root in sys.argv[1:]:
    for d, _, fs in os.walk(root):
        for f in fs:
            p = os.path.join(d, f)
            try:
                with open(p, "rb") as h:
                    if h.read(2) != b"MZ": continue
                    h.seek(60); e = struct.unpack("<I", h.read(4))[0]; h.seek(e); q = h.read(400)
                    if q[:4] != b"PE\0\0": continue
                    o = 24+(144 if q[24:26] == b"\x0b\x02" else 128); a, n = struct.unpack("<II", q[o:o+8])
                    if not a or n < 500: continue
                    h.seek(a); b = h.read(n)
            except (OSError, struct.error): continue
            k = hashlib.sha1(b).digest()
            if k in seen: continue
            seen.add(k); ms = b"Microsoft Code Signing PCA" in b or b"Microsoft Windows Production PCA" in b or b"Microsoft Windows Verification PCA" in b; st = b"Microsoft Time-Stamp PCA" in b or b"Microsoft Time-Stamp Service" in b
            C[("Microsoft" if ms else "another maker", "Microsoft's time stamp" if st else "another or none")] += 1
print(len(seen), "different signature blocks"); [print(f"{n:5}  made by {a:14} | {b}") for (a, b), n in sorted(C.items())]
