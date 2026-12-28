"""lengths.py DIR PROGRAM ...: functions by their length alone (end less begin, low byte, as an angle), pieces of 1,000 rows at every row of each program's table. Finds near versions. With a first argument like "=FILE" the table is taken from that file with noise of 25 (control)."""
import sys, pathlib, struct, numpy as np, scipy.fft as sf
rng = np.random.default_rng(0)
def rows(f):
    b = open(f, "rb").read(); p = struct.unpack_from("<I", b, 60)[0]
    if struct.unpack_from("<H", b, p+4)[0] != 0x8664: return None
    a, n = struct.unpack_from("<II", b, p+24+112+24); ns, oh = struct.unpack_from("<H", b, p+6)[0], struct.unpack_from("<H", b, p+20)[0]
    for i in range(ns):
        vs, va, rs, ro = struct.unpack_from("<IIII", b, p+24+oh+40*i+8)
        if va <= a < va+max(vs, rs): return np.frombuffer(b, "u1", n//12*12, a-va+ro).reshape(-1, 12).astype(float)
if sys.argv[1][0] == "=": P = rows(sys.argv[1][1:])[20000:72000]; P = P+rng.normal(0, 25, P.shape)
else: T = np.load(sys.argv[1]+"/table.npy").astype(float); P = T[325:43995+8817]
def ang(t): z = np.exp(2j*np.pi*(t[:, 4]-t[:, 0])/256); return z-z.mean()
H = ang(P); W = 1000; K = range(0, len(H)-W+1, W)
for f in sys.argv[2:]:
    q = rows(f)
    if q is None: continue
    z = ang(q); N = sf.next_fast_len(len(z)+W); Z = sf.fft(z, N); g = []; v = []
    for a in K:
        h = H[a:a+W]; r = np.abs(sf.ifft(Z*np.conj(sf.fft(h, N))))[:len(z)-W+1]/W/np.std(h)/np.std(z); k = int(np.argmax(r)); m = float(r[k]); r[max(0, k-2):k+3] = 0; v.append(m)
        if m > 2*r.max(): g.append((a, k, round(m, 2)))
    up = sum(y[1] > x[1] for x, y in zip(g, g[1:])); print(f"{'/'.join(pathlib.Path(f).parts[-4:]):60s} rows {len(q):6d}: {len(g)} of {len(K)} pieces have one place, {up} rising, median likeness {np.median(v):.3f}, best {max(v):.3f}", g[:3], g[-2:], flush=True)
