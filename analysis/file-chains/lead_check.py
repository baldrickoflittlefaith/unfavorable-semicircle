"""Lead's check of the CRC-32 table in LOCUS 6, 2:07:27. The search compared its first 192 bytes only. Here the table is calculated from its formula and the 832 bytes that nobody compared are predicted and looked for alone, in ten minutes of sound.
Then: do the further tables follow that zlib keeps from version 1.2.0 on (tables 1 to 3, and 4 to 7 with the bytes of each number turned round)? Likeness = correlation of the high bytes' heights, slow drift removed from both alike, 1 = identical.
Rivals: the same bytes in each number's reverse order, the numbers shuffled, and the table of another common checksum (CRC-32C).
   python -B analysis/file-chains/lead_check.py FILE_OF_LOCUS_6"""
import sys, subprocess, numpy as np
from scipy.signal import resample_poly, fftconvolve
from scipy.ndimage import uniform_filter1d
def ff(*a, inp=None): return subprocess.run(["ffmpeg", "-nostdin", "-v", "error"][(inp is not None):] + list(a), input=inp, capture_output=True, check=True).stdout if inp is None else subprocess.run(["ffmpeg", "-v", "error"] + list(a), input=inp, capture_output=True, check=True).stdout
T = np.frombuffer(ff("-f", "alaw", "-ar", "8000", "-ac", "1", "-i", "-", "-f", "s16le", "-", inp=bytes(range(256))), "<i2").astype(float)
def tables(poly):
    t = [[0] * 256 for _ in range(8)]
    for n in range(256):
        c = n
        for _ in range(8): c = (c >> 1) ^ (poly if c & 1 else 0)
        t[0][n] = c
    for n in range(256):
        for k in range(1, 4): t[k][n] = (t[k - 1][n] >> 8) ^ t[0][t[k - 1][n] & 255]
    for k in range(4): t[k + 4] = [int.from_bytes(v.to_bytes(4, "little"), "big") for v in t[k]]
    return np.array(t, "<u4")
Z = tables(0xEDB88320); C = tables(0x82F63B78); by = lambda a: np.ascontiguousarray(a, "<u4").view("u1")
START, LEN = 7200, 600                                                              # 2:00:00 to 2:10:00
x = np.frombuffer(ff("-ss", str(START), "-t", str(LEN), "-i", sys.argv[1], "-map", "0:a:0", "-ac", "1", "-ar", "5760", "-f", "f32le", "-"), "<f4").astype(float)      # 16 points to a value
hp = lambda v: v - uniform_filter1d(v, 41)
S = [hp(x[p::32]) for p in range(32)]                                                # every second value, at each of 32 places
def look(b):
    h = hp(T[b ^ 128]); h = (h - h.mean()) / np.linalg.norm(h - h.mean()); o = np.ones(len(h)); R = []
    for s in S:
        num = fftconvolve(s, h[::-1], "valid"); e = fftconvolve(s * s, o, "valid") - fftconvolve(s, o, "valid") ** 2 / len(h); R.append(num / np.sqrt(np.maximum(e, 1e-12)))
    R = np.array(R); p, i = np.unravel_index(R.argmax(), R.shape); far = R.copy(); far[:, max(0, i - 3):i + 4] = -1; return R[p, i], START + (i * 32 + p) / 5760, far.max()
rng = np.random.default_rng(5); full = by(Z[0])
a = look(full[:192]); r = look(full[192:]); print("bytes 1 to 192:    likeness %.3f at %.3f s, best elsewhere %.3f" % a); print("bytes 193 to 1024: likeness %.3f at %.3f s, best elsewhere %.3f; expected %.3f s" % (*r, a[1] + 192 * 2 / 360))
for n, b in (("turned numbers", by(Z[4])), ("CRC-32C", by(C[0]))): print("rival, %s: %.3f at %.1f s" % ((n,) + look(b[192:])[:2]))
print("rival, 20 shuffled tables: highest %.3f" % max(look(by(rng.permutation(Z[0])))[0] for _ in range(20)))
t0 = r[1] - 192 * 2 / 360
for k in range(1, 8): v = look(by(Z[k])); print("zlib's table %d: likeness %.3f at %.3f s, best elsewhere %.3f; its place after table 0 would be %.3f s" % (k, *v, t0 + k * 1024 * 2 / 360))
