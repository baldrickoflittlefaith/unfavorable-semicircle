"""How many bytes has a row of the export and import table in genuine Unreal packages? Calculated from each file's own counts and offsets.   python3 -I rows_of_genuine.py FOLDER...
Only packages of the first six years' form are read (magic 9E2A83C1). The files are not kept in the repository; their hashes are in analysis/season15/ue4/controls.txt."""
import struct, glob, sys
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d + "/*")):
        b = open(f, "rb").read()
        if b[:4] != bytes.fromhex("c1832a9e"): continue
        p = 4; leg = struct.unpack_from("<i", b, p)[0]; p += 4 if leg == -4 else 8
        v = struct.unpack_from("<i", b, p)[0]; p += 8; p += 4 + 20 * struct.unpack_from("<i", b, p)[0]; p += 4; n = struct.unpack_from("<i", b, p)[0]; p += 4 + (n if n > 0 else -2 * n); p += 12
        for q in (p, p + 8):
            ec, eo, ic, io, dep = struct.unpack_from("<iiiii", b, q)
            if 0 < ec < 9999 and 0 < ic < 9999 and 0 < io < eo < dep <= len(b): print(f"{f.split('/')[-1][:12]}  file version {v}: {ec} exports of {(dep - eo) / ec:g} bytes, {ic} imports of {(eo - io) / ic:g} bytes"); break
