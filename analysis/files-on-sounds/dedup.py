"""dedup.py CORPUS OUT : leaves out what stands word for word in an earlier file. As analysis/program-files/dedup.py (cuts set by the bytes themselves, pieces of 4,096 bytes or more, a piece is left out if it and its neighbours came together before), but files are taken in parts of 32 MB that overlap by 1,024 bytes, to keep the memory small.
OUT.tsv: start, size, SHA-256 of the file, 1, name, folder, place in the file."""
import sys, hashlib, numpy as np
g = np.random.default_rng(5); T = g.integers(1, 1 << 62, 256, dtype=np.uint64); B = np.memmap(sys.argv[1]+".bin", "u1", "r"); seen = set(); pos = 0; n = 0; o = open(sys.argv[2]+".bin", "wb"); t = open(sys.argv[2]+".tsv", "w"); P = 1 << 25
for l in open(sys.argv[1]+".tsv"):
    q = l.rstrip("\n").split("\t"); A, Z = int(q[0]), int(q[1])
    for a0 in range(0, Z, P):
        a = A+a0; z = min(P+1024, Z-a0)
        if z <= 1024 and a0: continue
        b = np.asarray(B[a:a+z]); w = T[b]; w[1:] ^= w[:-1] >> np.uint64(7); np.cumsum(w, dtype=np.uint64, out=w); k = np.flatnonzero(((w[32:]-w[:-32]) >> np.uint64(20)) & np.uint64(8191) == 0)+33; del w; cut = [0]
        for i in k.tolist():
            if i-cut[-1] >= 4096 and z-i >= 4096: cut.append(i)
        cut.append(z); d = [hashlib.md5(b[i:j]).digest() for i, j in zip(cut, cut[1:])]; e = [b"" if not a0 else b"part"]+d+[b"end"]; p = [hash(x+y) for x, y in zip(e, e[1:])]
        old = [p[i] in seen and p[i+1] in seen or (len(d) == 1 and d[0] in seen) for i in range(len(d))]; seen.update(p); seen.update(d) if len(d) == 1 else None; i = 0
        while i < len(d):
            if old[i]: i += 1; continue
            j = i
            while j < len(d) and not old[j]: j += 1
            s, f = cut[i], cut[j]; o.write(b[s:f].tobytes()); t.write(f"{pos}\t{f-s}\t{q[2]}\t1\t{q[4]}\t{q[5]}\t{a0+s}\n"); pos += f-s; n += 1; i = j
print(f"{n} stretches, {pos:,} bytes of {len(B):,}")
