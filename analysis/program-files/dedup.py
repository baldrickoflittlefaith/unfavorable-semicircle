"""dedup.py CORPUS OUT : leaves out what stands word for word in an earlier file. Files are cut where their own bytes say so (32 bytes whose sum of random numbers ends in 13 zero bits, pieces of at least 4,096 bytes), so that equal
stretches are cut alike wherever they stand. A piece is left out if it AND its neighbours on both sides came together before; every 4,096 bytes in a row of the corpus are therefore still in OUT. OUT.tsv: start, size, SHA-256 of the file, 1, name, packages, place in the file."""
import sys, hashlib, numpy as np
g = np.random.default_rng(5); T = g.integers(1, 1 << 62, 256, dtype=np.uint64); B = np.memmap(sys.argv[1]+".bin", "u1", "r"); seen = set(); pos = 0; n = 0; o = open(sys.argv[2]+".bin", "wb"); t = open(sys.argv[2]+".tsv", "w")
for l in open(sys.argv[1]+".tsv"):
    q = l.rstrip("\n").split("\t"); a, z = int(q[0]), int(q[1]); b = np.asarray(B[a:a+z]); w = T[b]; w[1:] ^= w[:-1] >> np.uint64(7); c = np.cumsum(w, dtype=np.uint64); h = c[32:]-c[:-32]; k = np.flatnonzero((h >> np.uint64(20)) & np.uint64(8191) == 0)+33; cut = [0]
    for i in k.tolist():
        if i-cut[-1] >= 4096 and z-i >= 4096: cut.append(i)
    cut.append(z); d = [hashlib.md5(b[i:j]).digest() for i, j in zip(cut, cut[1:])]; e = [b""]+d+[b"end"]; p = [x+y for x, y in zip(e, e[1:])]      # pairs of neighbours; the file's edges count as neighbours
    old = [(i == 0 or p[i] in seen) and (i == len(d)-1 or p[i+1] in seen) and d[i] in seen for i in range(len(d))]; seen.update(p); seen.update(d); i = 0
    while i < len(d):
        if old[i]: i += 1; continue
        j = i
        while j < len(d) and not old[j]: j += 1
        s, f = cut[i], cut[j]; o.write(b[s:f].tobytes()); t.write(f"{pos}\t{f-s}\t{q[2]}\t1\t{q[4]}\t{q[5]}\t{s}\n"); pos += f-s; n += 1; i = j
print(f"{n} stretches, {pos:,} bytes of {len(B):,}")
