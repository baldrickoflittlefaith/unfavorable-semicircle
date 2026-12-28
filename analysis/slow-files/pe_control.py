"""pe_control.py FILE.exe..: the function table (.pdata) of ordinary 64-bit Windows programs, put through the same test. Read only, never run."""
import sys, struct, numpy as np
for f in sys.argv[1:]:
    b = open(f, "rb").read()
    if b[:2] != b"MZ": continue
    pe = struct.unpack_from("<I", b, 60)[0]; mach, ns = struct.unpack_from("<HH", b, pe+4); oh = struct.unpack_from("<H", b, pe+20)[0]
    for s in range(ns):
        h = b[pe+24+oh+40*s:][:40]; vs, va, rs, ro = struct.unpack_from("<4I", h, 8)
        if h[:6] == b".pdata" and mach == 0x8664:
            r = np.frombuffer(b[ro:ro+min(vs, rs)//12*12], "u1").reshape(-1, 12).astype(float)
            if len(r) < 100: continue
            k = lambda a, c: float(np.corrcoef(a, c)[0, 1]); print(f.split("/")[-1], "rows", len(r), "| end low with next begin low %.2f" % k(r[:-1, 4], r[1:, 0]), "| 2 to 10 rows on, highest %.2f" % max(abs(k(r[:-d, 4], r[d:, 0])) for d in range(2, 11)), "| same row %.2f" % k(r[:, 4], r[:, 0]))
