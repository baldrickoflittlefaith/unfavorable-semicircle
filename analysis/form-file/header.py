"""Is there a VTF header where the picture set says one must be?  python3 -B header.py FOLDER_WITH_FORMn.npy"""
import sys, struct, numpy as np, scipy.signal as ss
W = sys.argv[1]; X = [np.load(W + "/form%d.npy" % i, mmap_mode="r")[0] for i in range(3)]; N = 8192
a = np.asarray(X[2][200 * 44100:220 * 44100], float); f, p = ss.welch(a, 44100, nperseg=1024, nfft=N); lp = np.log(p); lp[f > 15000] = lp[np.flatnonzero(f <= 15000)[-1]]
c = np.fft.ifft(np.concatenate([lp, lp[-2:0:-1]]) / 2).real; w = np.zeros(N); w[0] = 1; w[1:N // 2] = 2; w[N // 2] = 1; EQ = np.fft.ifft(np.exp(np.fft.fft(c * w))).real[:1024]; EQ /= EQ[0]
BP = ss.firwin(63, [1500, 15000], fs=44100, pass_zero=False)
def header(ver, wd, ht, frames, fmt, mips, size, low=13):
    h = bytearray(size); k = np.zeros(size, bool)
    def put(o, b): h[o:o + len(b)] = b; k[o:o + len(b)] = True
    put(0, b"VTF\0" + struct.pack("<III", 7, ver, size)); put(16, struct.pack("<HH", wd, ht)); put(24, struct.pack("<HH", frames, 0)); put(28, bytes(4)); put(44, bytes(4)); put(48, struct.pack("<f", 1.0)); put(52, struct.pack("<IB", fmt, mips)); put(57, struct.pack("<IBB", low, 16, 16))
    if size >= 80: put(63, struct.pack("<H", 1)); put(65, bytes(size - 65)) if size == 80 else None
    return np.frombuffer(bytes(h), np.uint8).astype(float), k
def wave(b):
    y = np.convolve(np.r_[np.full(64, 127.5), b, np.full(40, 127.5)] - 127.5, EQ)[:len(b) + 104]; y = np.clip(y / 20, -1, 1); return np.convolve(y, BP, "same")[64:64 + len(b)]
def slide(x, t, k):      # weighted correlation of the known places at every start
    m = k.astype(float); q = np.asarray(ss.fftconvolve(x, BP, "same"), float); n = m.sum(); mt = (t * m).sum() / n; tt = (t - mt) * m
    o = lambda s, v: ss.oaconvolve(s, v[::-1], "valid"); sx = o(q, m); return o(q, tt) / np.sqrt(np.maximum(o(q * q, m) - sx * sx / n, 1e-9) * (tt @ tt))
if __name__ == "__main__":
    x = np.asarray(X[2], np.float64)
    for name, at, hs in (("512 x 512, 46 pictures, DXT1", 19722480 - 736 - 128, [("7.%d, %d bytes, format %d" % (v, s, F), header(v, 512, 512, 46, F, 10, s)) for v, s in ((0, 64), (1, 64), (2, 80)) for F in (13, 20)]),
                         ("next file, DXT5, 1 picture, any size", 27759700, [("7.%d, %d bytes, %d x %d" % (v, s, a, b), header(v, a, b, 1, 15, int(np.log2(max(a, b))) + 1, s)) for v, s in ((1, 64), (2, 80)) for a, b in ((2048, 2048), (1024, 1024), (4096, 2048))])):
        print(name)
        for lab, (b, k) in hs:
            r = slide(x, wave(b), k); L = len(b); c0 = at - (L if "46" in name else 0); g = r[c0 - 400:c0 + 400]; m = r[:len(r) // 800 * 800].reshape(-1, 800).max(1)
            print("  %-28s best near the predicted place %.3f at %d; share of windows elsewhere that reach it %.5f; best anywhere %.3f at %d" % (lab, g.max(), c0 - 400 + g.argmax(), (m >= g.max()).mean(), r.max(), r.argmax()), flush=True)
