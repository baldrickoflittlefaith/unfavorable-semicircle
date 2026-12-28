"""signature.py BROAD.npy SIGNED_LONG SIGNED_SHORT : the pieces of a Microsoft signature in BROAD. SIGNED_LONG: a file with the certificates found at the start (netfx 4.5, Microsoft.Windows.ApplicationServer.Applications.dll.mui.x86); SIGNED_SHORT: a file whose signer's part is of the short kind (EFTools of Visual Studio 2013, ide_ko_SqlServer). Prints likeness and places only; names, serial numbers and digests are not read."""
import sys, re, struct, numpy as np
x = np.load(sys.argv[1], mmap_mode="r"); FS = 44100; g = np.random.default_rng(1)
def kern(d): return np.sinc(.955*d)*.955*np.where(abs(d) < 60, np.cos(np.pi*d/120)**2, 0)
def rd(p, T0, R): s = (T0+p/R)*FS; h = np.floor(s).astype(int); q = s-h; f = lambda k: np.asarray(x[h+k], "f8"); a, b, c, d = f(-1), f(0), f(1), f(2); return ((b+.5*q*(c-a+q*(2*a-5*b+4*c-d+q*(3*(b-c)+d-a))))/16384*128+128).clip(0, 255)
def block(p): b = open(p, "rb").read(); e = struct.unpack("<I", b[60:64])[0]; k = e+24+(112 if b[e+24:e+26] == b"\x0b\x02" else 96)+32; o, l = struct.unpack("<II", b[k:k+8]); return b[o+8:o+l]
cc = lambda a, b: float(np.corrcoef(a, b)[0, 1])
def mod(s, p): q = np.arange(int(p[0])-60, int(p[-1])+62); return (kern(p[:, None]-q[None])@np.where((q >= 0) & (q < len(s)), s[np.clip(q, 0, len(s)-1)], 0)).clip(0, 255)
L = block(sys.argv[2]); s = np.frombuffer(L, "u1").astype(float); C = {n: a for n, a in (("Code Signing PCA", 2608), ("Time-Stamp PCA", 4080))}
print("START. place fitted on the first 60 values of 'Code Signing PCA', then followed (byte of the block: likeness of 60 values)")
best = (-1,)
for t in np.arange(.0258, .0262, 2e-5):
    y = rd(np.arange(60.), t, 4419.19)
    for b in range(2700, 2900): best = max(best, (cc(y, mod(s, np.arange(b, b+60.))), t, b))
r, t0, b0 = best; print("fit %.3f at %.5f s = byte %d" % best); f = [(a, cc(rd(np.arange(a, a+60.), t0, 4419.19), mod(s, np.arange(a, a+60.)+b0))) for a in range(0, 2040, 60)]; print(" ".join("%d:%.2f" % (a+b0, c) for a, c in f)); k = np.arange(300, 540.); print("240 values of a key: %.3f | backwards %.3f | 10,000 orders %.3f" % (cc(rd(k, t0, 4419.19), mod(s, k+b0)), cc(rd(k, t0, 4419.19), mod(s, k+b0)[::-1]), max(abs(cc(rd(k, t0, 4419.19), g.permutation(mod(s, k+b0)))) for _ in range(10000))))
print("MIDDLE, 1,040.48 s. place and rate fitted on bytes 5,028 to 5,300 of the block"); A = np.arange(5028, 5300.); MA = mod(s, A)
r, t0, R = max((cc(rd(A-5028, t, R), MA), t, R) for R in np.arange(4405, 4434, 1.) for t in np.arange(1040.475, 1040.49, 2e-5)); J = np.arange(5310, 5510.); v = rd(J-5028, t0, R); M = mod(s, J); print("fit %.3f at %.5f s, %.0f a second; next 200 values, random seal: %.3f | backwards %.3f | 10,000 orders %.3f" % (r, t0, R, cc(v, M), cc(v, M[::-1]), max(abs(cc(v, g.permutation(M))) for _ in range(10000))))
print(" ".join("%d:%.2f" % (a, cc(rd(np.arange(a, a+40.)-5028, t0, R), mod(s, np.arange(a, a+40.)))) for a in range(4000, 5700, 40)))
S = block(sys.argv[3]); s2 = np.frombuffer(S, "u1").astype(float); i0 = [m.start() for m in re.finditer(rb"\x30\x82..\x02\x01\x01\x30", S, re.S)][0]; T1 = t0+(i0-5028)/R
print("SIGNER'S PART of a short block (%d bytes), 24 values each, the best within 1.5 of a fixed shift" % len(S))
for d0 in (-75.7, -91.7, -60.7, -106.7, 0): print("shift %6.1f:" % d0, " ".join("%d:%.2f" % (a, max(cc(rd(np.arange(a, a+24.)+d, T1, 4419.19), mod(s2, np.arange(a, a+24.)+i0)) for d in np.arange(d0-1.5, d0+1.5, .1))) for a in range(-120, 1150, 24)))
