"""follow.py DIR : whole headers of WAV and PNG on the whole of BROAD. Run: PYTHON -B follow.py DIR"""
import sys, struct, zlib; from solver import *
x = np.load(sys.argv[1]+"/broad.npy", mmap_mode="r"); R = 4419.19; per = 3; S = {}
for c in (1, 2):
    for b in (8, 16):
        for r in (8000, 11025, 16000, 22050, 32000, 44100, 48000): S["WAV %d channel(s) %d bit %d" % (c, b, r)] = b"WAVEfmt "+struct.pack("<IHHIIHH", 16, 1, c, r, r*c*b//8, c*b//8, b)+b"data"
for w in (16, 24, 32, 48, 64, 96, 128, 256):
    for t in (2, 3, 6): h = b"IHDR"+struct.pack(">IIBBBBB", w, w, 8, t, 0, 0, 0); S["PNG %d wide, colour type %d" % (w, t)] = b"\x89PNG\r\n\x1a\n\0\0\0\r"+h+struct.pack(">I", zlib.crc32(h))
def model(b, g): T = torch.tensor(np.frombuffer(b, "u1").astype("f4"), device=dev); n = len(b); pos = torch.arange(1, n-1, 1/per, device=dev); return torch.clamp((kern(pos[:, None]-torch.arange(n, device=dev, dtype=torch.float32)[None], .955, 60)@T-128)*g+128, 0, 255)
rng = np.random.default_rng(1); K = [(k, g) for k in S for g in (1., 1.5)]; best = {}
for kind in ("as it is", "orders"):
    for L in sorted({len(S[k]) for k, g in K}):
        k_ = [q for q in K if len(S[q[0]]) == L]; m = torch.stack([model(S[k] if kind == "as it is" else bytes(rng.permutation(list(S[k])).astype("u1")), g) for k, g in k_]); lo = (1e9,)
        for a in np.arange(.01, 3198.5, 40.):
            for q in range(6):
                F = cuts(x, [a+q/6/R], R, int(min(40, 3198.9-a)*R)+50, per)[0].clamp(0, 255).unfold(0, m.shape[1], per); e = ((F**2).sum(1)[None]-2*m@F.T+(m**2).sum(1)[:, None])/m.shape[1]; e = torch.where(F.var(1)[None] > 300, e, 1e6*torch.ones_like(e)); v = e.min().item()
                if v < lo[0]: i = int(e.argmin()); lo = (v, k_[i//e.shape[1]], a+(i % e.shape[1])/R)
        print("%-8s %d bytes, %d forms: lowest misfit %.1f, %s at %.1f s" % (kind, L, len(k_), max(lo[0], 0)**.5, lo[1], lo[2]), flush=True)
