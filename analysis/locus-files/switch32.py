"""switch32.py ENTRIES DIR N...: place in memory of 32-bit code from its own jump tables. See CHECKS.txt. python3 -I -B"""
import sys, collections, numpy as np; K = int(sys.argv.pop(1))
for n in sys.argv[2:]:
    b = np.fromfile(f"{sys.argv[1]}/F{n}.bin", "u1").astype("i8"); N = len(b); d = b[:-3]+(b[1:-2] << 8)+(b[2:-1] << 16)+(b[3:] << 24); i = np.flatnonzero((np.abs(b[:-8]-0xff) <= 2) & (np.abs(b[1:-7]-0x24) <= 0) & np.isin(b[2:-6], [0x85, 0x8d, 0x95])); c = collections.Counter()
    for p in i:
        a = int(d[p+3])
        if not 1 << 20 < a < 1 << 26: continue
        for t in range(p+7, min(p+4000, N-20)):          # table supposed at t
            D = a-t; e = d[t:t+4*K+5:4]-D
            if (np.abs(e-p) < 6000).sum() >= K: c[D] += 1
    print("LOCUS", n, len(i), "jumps;", [(k, hex(k), v) for k, v in c.most_common(4)])
