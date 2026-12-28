"""second.py WORK : step 2. Corpus of whole Unreal files (WORK/u.bin, nothing left out) and pieces of 512 values, end to end, of every BELT and RATE stream. Then: seek.py WORK/u WORK/two WORK/two/r.npz"""
import sys, os, pickle, numpy as np
W = sys.argv[1]; os.makedirs(W+"/two", exist_ok=True); B = np.memmap(W+"/c.bin", "u1", "r"); pos = 0; n = 0; o = open(W+"/u.bin", "wb"); t = open(W+"/u.tsv", "w")
for l in open(W+"/c.tsv"):
    q = l.rstrip("\n").split("\t"); a, z = int(q[0]), int(q[1])
    if q[5] not in ("ue4", "belt-unreal", "hull-blueprint") or bytes(B[a:a+4]) != b"\xc1\x83\x2a\x9e": continue
    o.write(B[a:a+z].tobytes()); t.write(f"{pos}\t{z}\t{q[2]}\t1\t{q[4]}\t{q[5]}\t0\n"); pos += z; n += 1
print(n, "packages,", pos, "bytes"); ST = [s for s in pickle.load(open(W+"/streams.pkl", "rb")) if s["name"].startswith(("BELT", "RATE"))]; P = []; M = []
for j, s in enumerate(ST):
    v = s["v"]; k = 512 if len(v) >= 700 else 256; s["n"] = k
    for i in range(0, len(v)-k+1, k):
        w = v[i:i+k]
        if w.std() > np.std(v)/4: P.append(np.pad(w, (0, 512-k))); M.append((j, i, 0, int(len(M) % 4 == 0)))
pickle.dump(ST, open(W+"/two/streams.pkl", "wb")); np.savez(W+"/two/pieces.npz", P=np.stack(P).astype("f4"), M=np.array(M)); print(len(ST), "sounds,", len(P), "pieces")
