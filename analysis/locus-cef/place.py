"""place.py DLL DIR: likeness of every block of the nine soundtracks on their one line in the file; line fixed, one byte of slip allowed. python3 -I -B"""
import sys, numpy as np
a = np.arange(256) ^ 0x55; s = (a & 0x70) >> 4; m = (a & 15) << 4; v = np.where(s == 0, m+8, (m+0x108) << np.maximum(s-1, 0)); L = np.where(a & 128, v, -v)/256
f = np.fromfile(sys.argv[1], "u1"); D = {3: 1810548, 1: 6527444, 15: 11244340, 12: 15961236, 8: 20678132, 0: 28143578, 13: 42294341, 4: 47011237, 9: 56445030}
def like(u, p, W):
    n = len(u)//W; x = L[u[:n*W]].reshape(n, W); y = L[f[p:p+n*W]].reshape(n, W); x = x-x.mean(1, keepdims=True); y = y-y.mean(1, keepdims=True)
    k = (x*x).mean(1) >= 16; return ((x*y).sum(1)/np.sqrt((x*x).sum(1)*(y*y).sum(1)+1e-9)), k
for t, p in D.items():
    u = np.fromfile(f"{sys.argv[2]}/F{t}.bin", "u1"); o = []
    for W in (256, 4096):
        R = [like(u, p+d, W) for d in (-1, 0, 1)]; r = np.max([q[0] for q in R], 0); k = R[0][1]; z = like(u[::-1], p, W); c = like(u, p+5000, W)
        o.append(f"{W}: {(r[k] >= .95).mean():.4f} of {k.sum()} at 0.95, middle {np.median(r[k]):.4f}; reversed {(z[0][z[1]] >= .95).mean():.4f}; 5,000 away {(c[0][c[1]] >= .95).mean():.4f}")
    e = np.abs(L[u]-L[f[p:p+len(u)]]); print(f"LOCUS {t:2d} at {p:,} to {p+len(u):,} | "+" | ".join(o)+f" | bytes exactly equal {np.mean(u == f[p:p+len(u)]):.3f}", flush=True)
