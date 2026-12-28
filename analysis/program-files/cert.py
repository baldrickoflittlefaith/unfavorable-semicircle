"""cert.py BROAD.npy SIGNED_FILE OUT.der : the time stamp certificate of SIGNED_FILE against BROAD's end, bytes 125 to 1,270 of the block (the certificate alone; digest and lengths left out). Writes the block of the file for openssl. Prints scores."""
import sys, struct, numpy as np
src = open(__file__.replace("cert.py", "signed.py")).read().split("h = lambda s")[0]; exec(src); b = open(sys.argv[2], "rb").read(); e = struct.unpack("<I", b[60:64])[0]; k = e+24+(112 if b[e+24:e+26] == b"\x0b\x02" else 96)+32; o, l = struct.unpack("<II", b[k:k+8]); c = np.frombuffer(b[o:o+l], "u1").astype(float); open(sys.argv[3], "wb").write(b[o+8:o+l])
def mf(c, a, z, d=0.): pos = np.arange(a, z, .5); y = rd(424.125+d+pos); q = np.arange(a-60, z+60); q = q[(q >= 0) & (q < len(c))]; m = np.clip(kern(pos[:, None]-q[None])@c[q], 0, 255); return float(np.sqrt(np.mean((m-y)**2))), m, y
print("per 32 bytes, 0 to 1,280:", [round(mf(c, a, a+32)[0]) for a in range(0, 1280, 32)])
end = next((a for a in range(1300, 1800, 4) if rd(424+np.arange(a, a+8.)).std() < 1), 1800); print("the sound falls silent at byte", end, "of the block")
m, w, y = mf(c, 128, 1270); print(f"certificate, bytes 128 to 1,270: misfit {m:.1f}, likeness {np.corrcoef(w, y)[0, 1]:.4f}; 5 bytes off {min(mf(c, 128, 1270, d)[0] for d in (-5, 5)):.1f}")
g = np.random.default_rng(1); key = slice(530, 790); r = c.copy(); f = [];  m0 = mf(c, 540, 780)[0]
for _ in range(1000): r[key] = g.permutation(c[key]); f.append(mf(r, 540, 780)[0])
print(f"key alone (240 random bytes): misfit {m0:.1f}; the same bytes in 1,000 orders {min(f):.1f}")
pos = np.arange(1, 40, .25); y = rd(424.125+pos); q = np.arange(0, 100); K = kern(pos[:, None]-q[None]); R_ = []
for L in range(2000, 40000, 8):
    for p in range(8):
        a = c[:100].copy(); n1 = L-12-p; a[[0, 1]] = L & 255, L >> 8; a[[10, 11]] = n1 >> 8, n1 & 255; a[[25, 26]] = (n1-15) >> 8, (n1-15) & 255; a[[29, 30]] = (n1-19) >> 8, (n1-19) & 255; R_.append((float(np.sqrt(np.mean((np.clip(K@a, 0, 255)-y)**2))), L, p))
R_.sort(); print("length of the block, by its four length fields: best", [(L, p, round(m, 1)) for m, L, p in R_[:6]], "; best more than 512 bytes from that", next((L, p, round(m, 1)) for m, L, p in R_ if abs(L-R_[0][1]) > 512), "; the pattern's own length", round(min(m for m, L, p in R_ if L == len(c)), 1)); print("lengths within 1.0 of the best: %d to %d" % (min(L for m, L, p in R_ if m < R_[0][0]+1), max(L for m, L, p in R_ if m < R_[0][0]+1)))
