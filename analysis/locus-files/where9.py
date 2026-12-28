"""where9.py DIR OFFICIAL LINES: address in memory of LOCUS 9. The official library and LOCUS 9 hold the same tables and texts (LINES from share.c with OUT). A pointer in an official table names a text; the same text in LOCUS 9 and the pointer standing in LOCUS 9's table give the address of LOCUS 9's beginning. python3 -I -B"""
import sys, collections, struct, numpy as np
b = np.fromfile(sys.argv[1]+"/F9.bin", "u1").astype("i8"); o = open(sys.argv[2], "rb").read(); q = np.array([[float(v) for v in l.split()] for l in open(sys.argv[3])]); q = q[(q[:, 2] >= .95) & (np.abs(q[:, 1]-50367000) < 3000)]; P, V = q[:, 0], q[:, 1].astype(int)
near = lambda p: int(V[min(len(P)-1, max(0, np.searchsorted(P, p)-1))]); lo, hi, d = 0x2f76400, 0x3b3ee00, 0xc00; c = collections.Counter(); t = 0
for p in range(0, len(b)-8):
    if not (b[p+7] == 0 and b[p+6] == 0 and b[p+5] == 0 and b[p+4] == 1): continue
    f = p+near(p); r = struct.unpack_from("<Q", o, f)[0]-0x180000000; g = r-d
    if not lo <= g < hi: continue
    e = g-50367000
    if not 0 < e < len(b): continue
    a = g-near(e); v = int(b[p]+(b[p+1] << 8)+(b[p+2] << 16)+((b[p+3]-0x80) << 24)); c[v-a] += 1; t += 1
print(t, "pointers; LOCUS 9 begins at 0x180000000 +", [(k, hex(k), n) for k, n in c.most_common(5)])
