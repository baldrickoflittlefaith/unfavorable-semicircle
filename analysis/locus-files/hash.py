"""hash.py DIR: which Chromium revision stands after "@" in LOCUS 9? Root error of 40 heights against each candidate, at its place and at the best other place. python3 -I -B"""
import sys, numpy as np
a = np.arange(256) ^ 0x55; s = (a & 0x70) >> 4; m = (a & 15) << 4; L = np.where(a & 128, 1, -1)*np.where(s == 0, m+8, (m+0x108) << np.maximum(s-1, 0))/256.
X = np.load(sys.argv[1]+"/F9.npy", mmap_mode="r"); p0 = 0x10f663; LO = np.array([0, 1, 2, 3, 4, 5, 255, 254]); c = {"49.0.2623.87": "d177478d466b84ab06f0f48081fc30e3b04be6ca", "49.0.2623.75": "76745cbfbdac04e2fe3204f8b4f96ae7dc6bfcfa", "49.0.2623.91": "b10fce996f8c1632db1fa864ef8e2aa26b47704e", "49.0.2623.110": "575538bc320e213510be1e66f3521382e615129d"}
a0 = p0-300000; Z = np.asarray(X[2*a0:2*(p0+300000)], "f8"); bo = LO[np.abs(Z[::2][:, None]-L[LO]).argmin(1)] > 127; h = Z[1::2]
def err(t):
    t = np.frombuffer(t.encode(), "u1").astype(int); e = sum((h[k:len(h)-40+k]-L[(t[k]-bo[k:len(h)-40+k]) & 255])**2 for k in range(40)); return np.sqrt(e/40)
for v, t in c.items(): e = err(t); q = p0-a0; w = e[q]; e[q] = 99; print(f"{v:14s} {t}  root error at the place {w:.2f}, best of 600,000 other places {e.min():.2f}")
e = err(c["49.0.2623.87"][::-1]); print(f"backwards      root error at the place {e[p0-a0]:.2f}")
rng = np.random.default_rng(1); r = [err("".join(rng.choice(list("0123456789abcdef"), 40)))[p0-a0] for _ in range(100)]; print("100 random revisions: smallest %.2f, middle %.2f" % (min(r), np.median(r)))
