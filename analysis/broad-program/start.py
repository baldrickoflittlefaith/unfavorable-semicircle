"""start.py BROAD.npy FOLDER... : the certificate at the very beginning of BROAD against the signature blocks of all programs and catalogues in the folders. Prints likeness, place and file names only."""
import sys, os, struct, hashlib, numpy as np
x = np.load(sys.argv[1], mmap_mode="r"); FS = 44100; R = 4419.19; T0 = .01886
def kern(d): return np.sinc(.955*d)*.955*np.where(abs(d) < 60, np.cos(np.pi*d/120)**2, 0)
def rd(p): s = (T0+p/R)*FS; h = np.floor(s).astype(int); q = s-h; f = lambda k: np.asarray(x[h+k], "f8"); a, b, c, d = f(-1), f(0), f(1), f(2); return ((b+.5*q*(c-a+q*(2*a-5*b+4*c-d+q*(3*(b-c)+d-a))))/16384*128+128).clip(0, 255)
A, Z = -28, 220; y = rd(np.arange(A, Z, 1.)); y = y-y.mean(); y /= np.sqrt((y**2).sum()); n = len(y); K = kern(np.arange(-40, 41.)); seen = set(); out = []; nf = 0
for t in sys.argv[2:]:
    for d, _, fs in os.walk(t):
        for f in fs:
            p = os.path.join(d, f)
            if os.path.islink(p) or os.path.getsize(p) < 512: continue
            with open(p, "rb") as h:
                b = h.read(4096)
                if b[:2] == b"MZ":
                    e = struct.unpack("<I", b[60:64])[0]
                    if e+200 > len(b) or b[e:e+4] != b"PE\0\0": continue
                    k = e+24+(112 if b[e+24:e+26] == b"\x0b\x02" else 96)+32; o, l = struct.unpack("<II", b[k:k+8])
                    if not l or l > 60000: continue
                    h.seek(o); s = h.read(l)
                elif b[:1] == b"\x30" and f.lower().endswith((".cat", ".p7b", ".p7x")) : h.seek(0); s = h.read()[-20000:]
                else: continue
            if len(s) < n+100 or (q := hashlib.sha1(s).digest()) in seen: continue
            seen.add(q); nf += 1; m = np.convolve(np.frombuffer(s, "u1").astype(float), K, "same").clip(0, 255); L = len(m)+n; c = np.fft.irfft(np.fft.rfft(m, 2*L)*np.conj(np.fft.rfft(y, 2*L)))[:len(m)-n+1]; S = np.r_[0, m.cumsum()]; Q = np.r_[0, (m**2).cumsum()]; v = Q[n:]-Q[:-n]-(S[n:]-S[:-n])**2/n; r = c/np.sqrt(v.clip(1)); i = int(r.argmax()); out.append((float(r[i]), i, len(s), len(s)-i-n, hashlib.sha1(s[i:i+n]).hexdigest()[:8], os.path.relpath(p, t)))
print(nf, "different blocks"); out.sort(reverse=True); u = {}
for r in out: u.setdefault(r[4], []).append(r)
for k, v in list(u.items())[:25]: print("%.3f place %d of %d, %d behind | %d files with these bytes, e.g. %s" % (*v[0][:4], len(v), v[0][5][-90:]))
