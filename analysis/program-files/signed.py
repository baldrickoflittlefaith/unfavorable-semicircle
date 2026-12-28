"""signed.py BROAD.npy CORPUS : is there a signature block after the filler at the end of BROAD, and is it that of a file held? Prints scores and file names only."""
import sys, struct, numpy as np
x = np.load(sys.argv[1], mmap_mode="r"); R = 4419.19; FS = 44100; g = np.random.default_rng(3); T0 = 3197.9548; per = 4
def kern(d): return np.sinc(.955*d)*.955*np.where(abs(d) < 60, np.cos(np.pi*d/120)**2, 0)
def rd(p): s = (T0+p/R)*FS; h = np.floor(s).astype(int); q = s-h; f = lambda k: np.asarray(x[h+k], "f8"); a, b, c, d = f(-1), f(0), f(1), f(2); return np.clip((b+.5*q*(c-a+q*(2*a-5*b+4*c-d+q*(3*(b-c)+d-a))))/16384*128+128, 0, 255)
h = lambda s: [None if p == "--" else int(p, 16) for p in s.split()]
SIG = h("-- -- 00 00 00 02 02 00 30 82 -- -- 06 09 2A 86 48 86 F7 0D 01 07 02 A0 82 -- -- 30 82 -- -- 02 01 01 31 0B 30 09 06 05 2B 0E 03 02 1A 05 00 30 -- 06 0A 2B 06 01 04 01 82 37 02 01 04 A0 -- 30 -- 30")
def misfit(t, d, known=None):
    """known bytes fixed, free bytes solved by least squares; misfit over the points nearer to a fixed byte than to a free one"""
    n = len(t); pos = np.arange(-.5, n-.5, 1/per); y = rd(424+d+pos); K = kern(pos[:, None]-np.arange(-20, n+20)[None]); fx = np.array([v is not None for v in t]); v = np.array([0 if q is None else q for q in t], float); full = np.zeros(n+40); full[20:20+n] = v; free = np.r_[np.ones(20, bool), ~fx, np.ones(20, bool)]
    near = fx[np.clip(np.round(pos).astype(int), 0, n-1)]; r = y-K@full; A = K[:, free]; s = np.linalg.solve(A.T@A+.3*np.eye(A.shape[1]), A.T@(r-100*A.sum(1)))+100; m = np.clip(K@full+A@s, 0, 255); return float(np.sqrt(np.mean((m-y)[near]**2)))
v = [q for q in SIG if q is not None]
def order():
    p = iter(g.permutation(v)); return [None if q is None else float(next(p)) for q in SIG]
D = [(misfit(SIG, d), d) for d in np.arange(-1, 1.01, .125)]; m, d0 = min(D); o = min(misfit(order(), d0) for _ in range(1000)); off = min(misfit(SIG, d0+k) for k in list(range(-40, 0))+list(range(1, 41)))
print(f"standard beginning of a signature, {len(v)} fixed bytes of {len(SIG)}: misfit {m:.1f} at {d0:+.3f}; 1,000 orders {o:.1f}; 1 to 40 values off {off:.1f}", flush=True)
B = np.memmap(sys.argv[2]+".bin", "u1", "r"); I = [l.rstrip("\n").split("\t") for l in open(sys.argv[2]+".tsv")]; out = []; n = 1200; pos = np.arange(0, n, .5); y = rd(424+d0+pos); K = kern(pos[:, None]-np.arange(n)[None]); ns = 0
for q in I:
    a = int(q[0]); z = int(q[1]); b = B[a:a+z]
    if bytes(b[:2]) != b"MZ": continue
    e = struct.unpack("<I", bytes(b[60:64]))[0]
    if e+200 > z or bytes(b[e:e+4]) != b"PE\0\0": continue
    mg = struct.unpack("<H", bytes(b[e+24:e+26]))[0]; k = e+24+(112 if mg == 0x20b else 96)+32; o, l = struct.unpack("<II", bytes(b[k:k+8]))
    if not l or o+n > z: continue
    ns += 1; c = b[o:o+n].astype(float); w = np.clip(K@c, 0, 255); s = np.sqrt(((w-y)**2).reshape(-1, 100).mean(1)); out.append((float(np.sqrt(((w-y)**2).mean())), int((s < 10).sum()), l, q[4].split("/")[0]+"/.../"+q[4].split("/")[-1]))
print(ns, "signed files held; whole misfit of the first 1,200 bytes, pieces of 50 bytes (of 24) under 10, length of the block")
for r in sorted(out)[:12]: print("   %5.1f  %2d  %6d  %s" % r)
print("most pieces:"); [print("   %5.1f  %2d  %6d  %s" % r) for r in sorted(out, key=lambda r: -r[1])[:8]]
