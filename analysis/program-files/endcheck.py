"""endcheck.py BROAD.npy FOLDER... : every signed Windows program in the folders against BROAD's end: the manifest, the length of its filler, the signature at once behind it, and the first 1,200 values of the block. Prints file names and numbers only."""
import sys, os, struct, hashlib, numpy as np
src = open(__file__.replace("endcheck.py", "signed.py")).read().split("h = lambda s")[0]; exec(src); n = 1200; pos = np.arange(0, n, .5); y = rd(424.125+pos); K = kern(pos[:, None]-np.arange(n)[None]); M = b'<assembly xmlns="urn:schemas-microsoft-com:asm.v1"'; seen = set(); out = []; pe = 0
for t in sys.argv[2:]:
    for d, _, fs in os.walk(t):
        for f in fs:
            p = os.path.join(d, f)
            if os.path.islink(p) or os.path.getsize(p) < 1024: continue
            b = open(p, "rb").read()
            if b[:2] != b"MZ" or (z := hashlib.sha1(b).digest()) in seen: continue
            seen.add(z); pe += 1; e = struct.unpack("<I", b[60:64])[0]
            if b[e:e+4] != b"PE\0\0": continue
            k = e+24+(112 if b[e+24:e+26] == b"\x0b\x02" else 96)+32; o, l = struct.unpack("<II", b[k:k+8])
            if not l or o+100 > len(b): continue
            i = b.rfind(M, 0, o); j = b.find(b"</assembly>", i)+11 if i >= 0 else -1; fill = 0
            while j > 0 and b[j+fill:j+fill+1] in (b"P", b"A", b"D", b"I", b"N", b"G", b"X"): fill += 1
            c = np.frombuffer(b[o:o+n].ljust(n, b"\0"), "u1").astype(float); m = float(np.sqrt(np.mean((np.clip(K@c, 0, 255)-y)**2))); q = np.sqrt(((np.clip(K@c, 0, 255)-y)**2).reshape(-1, 100).mean(1)); out.append((m, int((q < 10).sum()), l, j-i if i >= 0 else 0, fill, "at once" if j+fill == o else "later", os.path.basename(t.rstrip("/"))+"/.../"+f))
print(pe, "different Windows programs,", len(out), "signed. BROAD: manifest of 346 letters, filler 78, block at once"); print("fulfil the first two conditions:", sum(r[3] == 346 and r[4] == 78 and r[5] == "at once" for r in out), "; manifest of 346 and block at once:", sum(r[3] == 346 and r[5] == "at once" for r in out))
print("misfit | pieces of 50 under 10, of 24 | block | manifest | filler | block follows | file"); [print("%6.1f %3d %6d %5d %4d %-8s %s" % r) for r in sorted(out, key=lambda r: (-r[1], r[0]))[:45]]
