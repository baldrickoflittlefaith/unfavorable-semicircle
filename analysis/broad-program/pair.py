"""pair.py FOLDER... : files that hold BROAD's end, also inside larger files: (a) two manifests joined by the filler PA, the second of 346 letters; (b) that manifest, 78 letters of filler, a signature block at once. Prints names and counts."""
import sys, os, re, hashlib
M = b'<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">\r\n  <trustInfo xmlns="urn:schemas-microsoft-com:asm.v2">\r\n    <security>\r\n      <requestedPrivileges>\r\n        <requestedExecutionLevel level="asInvoker" uiAccess="false"></requestedExecutionLevel>\r\n      </requestedPrivileges>\r\n    </security>\r\n  </trustInfo>\r\n</assembly>'
N = re.escape(M).replace(b"asm\\.v2", b"asm\\.v[23]"); A = re.compile(rb'tedExecutionLevel>\r\n      </requestedPrivileges>\r\n    </security>\r\n  </trustInfo>\r\n</assembly>PA'+N); B = re.compile(N+rb'([PADINGX]{1,600})(..\0\0\0\x02\x02\0\x30\x82)?', re.S); seen = set(); nf = pe = nb = 0
for t in sys.argv[1:]:
    for d, _, fs in os.walk(t):
        for f in fs:
            p = os.path.join(d, f)
            if os.path.islink(p) or os.path.getsize(p) < 1024: continue
            b = open(p, "rb").read(); h = hashlib.sha1(b).digest()
            if h in seen: continue
            seen.add(h); nf += 1; pe += b[:2] == b"MZ"; nb += len(b)
            if not re.search(N, b): continue
            a = len(A.findall(b)); e = [(len(m.group(1)), bool(m.group(2))) for m in B.finditer(b)]; hit = any(x == (78, True) for x in e)
            print("BOTH" if a and hit else "pair" if a else "end " if hit else "text", "pairs", a, "fillers", e[:4], len(b), os.path.relpath(p, t))
print(nf, "different files,", pe, "of them programs,", nb, "bytes")
