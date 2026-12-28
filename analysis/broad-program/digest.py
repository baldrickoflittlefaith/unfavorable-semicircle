"""digest.py BROAD.npy FOLDER... : the program's own digest, 20 bytes in the block that begins at the end of BROAD, against that of every signed program and catalogue in the folders. The digest is solved from the sound as a likeness only; nothing is looked up by it."""
import sys, os, struct, hashlib, numpy as np
x = np.load(sys.argv[1], mmap_mode="r"); FS = 44100; R = 4419.5; T0 = 3197.95484
def kern(d): return np.sinc(.955*d)*.955*np.where(abs(d) < 60, np.cos(np.pi*d/120)**2, 0)
def rd(p): s = (T0+(424+p)/R)*FS; h = np.floor(s).astype(int); q = s-h; f = lambda k: np.asarray(x[h+k], "f8"); a, b, c, d = f(-1), f(0), f(1), f(2); return ((b+.5*q*(c-a+q*(2*a-5*b+4*c-d+q*(3*(b-c)+d-a))))/16384*128+128).clip(0, 255)
pos = np.arange(0, 1290, .5); y = rd(pos); K = kern(pos[:, None]-np.arange(1300)[None]); out = []; seen = set(); L = {}
for t in sys.argv[2:]:
    for d, _, fs in os.walk(t):
        for f in fs:
            p = os.path.join(d, f)
            if os.path.islink(p) or os.path.getsize(p) < 2048: continue
            with open(p, "rb") as h:
                b = h.read(4096)
                if b[:2] != b"MZ": continue
                e = struct.unpack("<I", b[60:64])[0]
                if e+200 > len(b) or b[e:e+4] != b"PE\0\0": continue
                k = e+24+(112 if b[e+24:e+26] == b"\x0b\x02" else 96)+32; o, l = struct.unpack("<II", b[k:k+8])
                if l < 1300 or l > 60000: continue
                h.seek(o-1); pre = h.read(1); s = h.read(1300)
            if len(s) < 1300: continue
            s = b"\0\0"[:0]+s; q = hashlib.sha1(s).digest()
            if q in seen: continue
            seen.add(q); i = s.find(b"\x05\x00\x04\x14", 60, 200)
            if i < 0: continue
            m = np.clip(K@np.frombuffer(s, "u1").astype(float), 0, 255); g = (pos >= i+4) & (pos <= i+23); r = float(np.corrcoef(m[g], y[g])[0, 1]); e = (m-y)**2; out.append((r, i+4, float(np.sqrt(e.mean())), float(np.sqrt(e[pos > 130].mean())), l, os.path.relpath(p, t))); L[l] = L.get(l, 0)+1
print(len(out), "different blocks with a SHA-1 digest; digest's place:", sorted({r[1] for r in out})); out.sort(reverse=True)
print("likeness of the digest | place | misfit of the whole 1,290 bytes | from byte 130 | length of block | file")
for r in out[:12]: print("%.3f %d %.1f %.1f %d %s" % (*r[:5], r[5][-110:]))
print("lowest misfit of the whole:"); [print("%.3f %d %.1f %.1f %d %s" % (*r[:5], r[5][-110:])) for r in sorted(out, key=lambda r: r[2])[:25]]
