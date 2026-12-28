"""cookie_exact.py V DIR NUMBER...: exact shared address of 48 8B 05 d32 48 33 C4 in DIR/hNUMBER.npy, from the heights (see cookie.py); then the steps between pieces."""
import sys, numpy as np; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from tofile import LO, L
V, D = sys.argv[1:3]; R = {}
for n in sys.argv[3:]:
    X = np.load(f"{D}/h{n}.npy"); l, h = X[::2], X[1::2]; bo = LO[np.abs(l[:, None]-L[LO]).argmin(1)] > 127; b = np.fromfile(f"{D}/h{n}.bin", "u1").astype("i8"); g = lambda k: b[k:len(b)-13+k]; A = lambda x: (x >= 0x40) & (x < 0x60); C = lambda x: (x >= 0xc0) & (x < 0xe0); near = lambda x, v: np.abs(x-v) <= 1
    i = np.flatnonzero(A(g(0)) & near(g(1), 0x8b) & near(g(2), 5) & A(g(7)) & near(g(8), 0x33) & C(g(9)))
    if len(i) < 8: print("LOCUS", n, "matches", len(i), "- too few"); continue
    o = []
    for off in (3, 4):
        d = sum(b[i+off+k] << 8*k for k in range(4)); s = i+7+d; s = s[s < 1 << 28]
        if not len(s): o.append((0, 0, 0, 0)); continue
        q = np.bincount(s >> 12); c = int((np.convolve(q, [1, 1], "same")).argmax()) << 12; cand = np.arange(max(0, c-2000000), c+2000000); tot = np.zeros(len(cand))
        for p in i:
            dd = cand-p-7; e = np.zeros(len(cand))
            for k in range(4): e += (h[p+off+k]-L[((dd >> 8*k)-bo[p+off+k]) & 255])**2
            tot -= np.minimum(e, 18)/.5
        j = tot.argmax(); far = np.abs(cand-cand[j]) > 16; o.append((int(cand[j]), tot[j], tot[far].max(), int((np.abs(s-cand[j]) < 70000*4).sum())))
    a = min(np.load(f"{V}/LOCUS{n}.npy", mmap_mode="r").shape[0], 1 << 40); R[n] = (o[0][0], (a-14)//2); print("LOCUS", n, "matches", len(i), "| address", o[0][0], "lead over the next address %.1f" % (o[0][1]-o[0][2]), "| luck (one byte on): lead %.1f" % (o[1][1]-o[1][2]), "| bytes in the soundtrack", R[n][1], flush=True)
k = sorted(R, key=lambda n: -R[n][0]); P = np.median([v[1] for v in R.values()])
for a, b in zip(k, k[1:]): d = R[a][0]-R[b][0]; print("LOCUS", a, "->", b, "step", d, "= %.5f soundtracks of %d, off by %d bytes" % (d/P, P, d-round(d/P)*P))
