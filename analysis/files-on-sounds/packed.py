"""packed.py IN OUT : leaves out compressed parts of large files: blocks of 1 MB, in stretches of 1 MB or more, whose bytes are as evenly spread as random ones (over 7.99 bits a byte). They would only match the archive itself; the files packed in them stand in the corpus unpacked. Small files (JPEG, small packages) stay whole."""
import sys, numpy as np
B = np.memmap(sys.argv[1]+".bin", "u1", "r"); o = open(sys.argv[2]+".bin", "wb"); t = open(sys.argv[2]+".tsv", "w"); pos = 0; M = 1 << 20; lost = 0
for l in open(sys.argv[1]+".tsv"):
    q = l.rstrip("\n").split("\t"); a, z, p = int(q[0]), int(q[1]), int(q[6]); keep = []
    for i in range(0, z, M):
        b = B[a+i:a+min(z, i+M)]
        if z >= M and len(b) >= M//4:
            c = np.bincount(b, minlength=256)/len(b); h = -(c[c > 0]*np.log2(c[c > 0])).sum()
            if h > 7.99-.002*(len(b) < M): lost += len(b); continue
        if keep and keep[-1][1] == i: keep[-1][1] = i+len(b)
        else: keep.append([i, i+len(b)])
    for i, j in keep:
        j2 = min(z, j+1024); o.write(B[a+i:a+j2].tobytes()); t.write(f"{pos}\t{j2-i}\t{q[2]}\t1\t{q[4]}\t{q[5]}\t{p+i}\n"); pos += j2-i
print(f"left out {lost:,} bytes; kept {pos:,}")
