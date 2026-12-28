"""readnoise.py: the heights of LOCUS's low and high bytes with the known library as input. Imported by the others; run alone it writes one soundtrack:
   python -B readnoise.py VDIR DLL OUT N [first byte] [bytes]     (N = number of the LOCUS video)
Model: 16-bit value = max((b-128)*256 + n, -32768); its two bytes are heard as A-law. Every second value is turned as in locus-values, which moves the band that the video lacks (above 0.468 of the clock) to the bottom; it is put back from the model.
OUT.npy: float32, rows = bytes of the library, columns = height of the low byte, height of the high byte (units of 1/128), after the missing band was put back."""
import sys, os, resource, numpy as np, scipy.fft as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/../locus-values"); from decode import law, load, parity
L = law("alaw"); NS = np.arange(-9, 14)
# places of locus-cef/place.txt; those of 1, 15, 12 and 8 are one byte higher here (align.py)
PLACE = {3: 1810548, 1: 6527445, 15: 11244341, 12: 15961237, 8: 20678133, 0: 28143578, 13: 42294341, 4: 47011237, 9: 56445030}
def expect(b):
    """heights of the low and the high byte for every b (rows) and every n of NS (columns), in load()'s turned form"""
    v = np.maximum((b.astype(int)[:, None] - 128) * 256 + NS, -32768); return L[v & 255], -L[(v >> 8) & 255]
LOW, HIGH = expect(np.arange(256)); P0 = np.exp(-.5 * (NS / 1.8) ** 2); P0 /= P0.sum()
def restore(y, b, it=14, cut=.032, s0=3., s1=.45):
    """y = low, high, low, high ... for the bytes b. Returns the heights with the missing band put back."""
    n = len(y); F = sf.rfft(y); free = np.arange(len(F)) / n < cut; A, B = LOW[b], HIGH[b]; e = np.empty(n); e[::2] = A @ P0; e[1::2] = B @ P0
    for i in range(it):
        Y = sf.rfft(e); Y[~free] = F[~free]; x = sf.irfft(Y, n); s = s0 * (s1 / s0) ** (i / (it - 1))
        W = P0 * np.exp(-.5 * (((x[::2, None] - A) / s) ** 2 + ((x[1::2, None] - B) / (s + .2)) ** 2)) + 1e-200; W /= W.sum(1, keepdims=True); e[::2] = (A * W).sum(1); e[1::2] = (B * W).sum(1)
    Y = sf.rfft(e); Y[~free] = F[~free]; return sf.irfft(Y, n)
def soundtrack(V, dll, N, k0=0, k1=None, M=8192, O=512):
    """heights for the library bytes PLACE[N]+k0 to +k1"""
    f = np.memmap(dll, "u1", "r"); nm = f"LOCUS{N}"; low = parity(V, nm); st = 14 + (low + 15) % 2; T = (len(np.load(f"{V}/{nm}.npy", mmap_mode="r")) - st + 1) // 2; k1 = min(k1 or T, T); X = np.empty((k1 - k0, 2), "f4"); a = k0
    while a < k1:
        s = min(max(0, a - O), T - M); z = min(s + M, T); y = load(V, nm, low, st - 1 + 2 * s, st - 1 + 2 * z); b = np.asarray(f[PLACE[N] + s:PLACE[N] + z]); x = restore(y, b).reshape(-1, 2); u = k1 if z == T else min(k1, z - O); X[a - k0:u - k0] = x[a - s:u - s]; a = u
    return X, np.asarray(f[PLACE[N] + k0:PLACE[N] + k1]).copy()
if __name__ == "__main__":
    V, dll, out, N = sys.argv[1:5]; N = int(N); r = [int(q) for q in sys.argv[5:7]]; X, b = soundtrack(V, dll, N, r[0] if r else 0, sum(r) if r else None); np.save(out, X)
    d = X[:, 1] - HIGH[b, 9]; g = b >= 1; print(f"LOCUS {N}: {len(b)} bytes; high byte less its height for n = 0: middle {np.median(d):+.3f}, spread (middle 68%) {np.diff(np.percentile(d, [16, 84]))[0]/2:.3f}; most memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/2**20:.2f} GB")
    E = np.abs(X[:, 0, None] - LOW[1][None, 1:]); q = np.array([np.std(d[a:a + 4096]) for a in range(0, len(d) - 4095, 4096)]); print("spread by 4,096 bytes: lowest, middle, highest", np.round(np.percentile(q, [0, 50, 100]), 2))
    h, ed = np.histogram(X[g, 0], np.arange(-33, 8.01, .25)); print("low byte heights:", " ".join(f"{a:.2f}:{c}" for a, c in zip(ed, h) if c > len(b) / 2000))
