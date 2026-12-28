"""png.py DIR : two places of BROAD against all PNG heads. Run: PYTHON -B png.py DIR"""
import sys, struct, zlib; from solver import *
x = np.load(sys.argv[1]+"/broad.npy", mmap_mode="r"); R = 4419.19; per = 3; H = []; nm = []
for w in range(8, 513):
    for h in {w, 2*w, w//2}:
        for d, t in ((8, 2), (8, 6), (8, 3), (4, 3), (2, 3), (1, 3), (8, 0), (1, 0), (8, 4), (16, 2), (16, 6)):
            for il in (0, 1): c = b"IHDR"+struct.pack(">IIBBBBB", w, h, d, t, 0, 0, il); H.append(b"\x89PNG\r\n\x1a\n\0\0\0\r"+c+struct.pack(">I", zlib.crc32(c))); nm.append((w, h, d, t, il))
B = np.array([np.frombuffer(q, "u1") for q in H], "f4"); W_ = B.copy(); W_[:, 29:33] = np.roll(B[:, 29:33], 37, 0); nxt = [b"PLTE", b"sRGB", b"gAMA", b"pHYs", b"tEXt", b"tRNS", b"iCCP", b"IDAT", b"cHRM", b"bKGD"]
def mod(T, g, i0, i1): T = torch.tensor(T, device=dev); n = T.shape[1]; pos = torch.arange(i0, i1, 1/per, device=dev); return torch.clamp((T@kern(pos[:, None]-torch.arange(n, device=dev, dtype=torch.float32)[None], .955, 60).T-128)*g+128, 0, 255)
for t in (849.7, 97.7):
    F = torch.cat([cuts(x, [t-.1+q/12/R], R, 900, per)[0].clamp(0, 255).unfold(0, 45*per, per) for q in range(12)]); r = []
    for g in (1., 1.2, 1.5, 1.7):
        for k, T in (("right sum", B), ("wrong sum", W_)):
            m = mod(T, g, 1, 32); f = F[:, per:per+m.shape[1]]; e = (((f**2).sum(1)[None]-2*m@f.T+(m**2).sum(1)[:, None])/m.shape[1]).clamp(min=0).sqrt(); j = int(e.argmin()); a, b = divmod(j, e.shape[1]); r.append((e.min().item(), k, g, nm[a], b))
    for k in ("right sum", "wrong sum"): q = min(z for z in r if z[1] == k); print("%.1f s, %s: %.2f, gain %.1f, (width, height, depth, type, interlace) %s" % (t, *q[1:2], q[0], q[2], q[3]))
    q = min(z for z in r if z[1] == "right sum"); T = np.zeros((len(nxt), 45), "f4"); T[:, 37:41] = [np.frombuffer(s, "u1") for s in nxt]; m = mod(T, q[2], 37, 40.7); f = F[q[4], 37*per:37*per+m.shape[1]]; print("   next block:", sorted((round(((f-a)**2).mean().sqrt().item(), 1), s.decode()) for a, s in zip(m, nxt))[:4])
