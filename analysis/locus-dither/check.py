"""check.py libcef.dll VIDEO N SECOND ...: second route, no code of the other scripts. One number starts everything: 1479098033, set before sample 0 of the WAV file; the library's byte 0 is sample 18,296,400 (or give another pair in SEED and START).
The WAV file is made again by rule (Audacity's published formula, written out here), 220,500 values at a time; its bytes are turned into A-law heights. Then: does the PART of the video's sound that the noise makes agree?
part of the noise = (wave with the noise) - (wave without it), both limited to 12-160 Hz; compared with (video) - (wave without noise). Luck: noise of the next draw, of the next value, of start 1."""
import sys, subprocess, numpy as np
SEED, START, BLOCK = 1479098033, 18296400, 220500; F = np.float32; COEF = [F(q) for q in (2.033, -2.165, 1.959, -1.590, .6149)]
def ahead(s, n):
    a, c, A, C = 1, 0, 214013, 2531011; n %= 1 << 31
    while n: a, c = (a * A, c * A + C) if n & 1 else (a, c); a &= 0xffffffff; c &= 0xffffffff; A, C = A * A & 0xffffffff, (C * A + C) & 0xffffffff; n >>= 1
    return (a * s + c) & 0xffffffff
def wav(lib, first, count, seed, late=0):
    """16-bit values number first to first+count of the WAV file"""
    out = []; k = first // BLOCK
    while k * BLOCK < first + count:
        s = ahead(seed, 2 * k * BLOCK + late); e = [F(0)] * 5; m = min(BLOCK, first + count - k * BLOCK); o = k * BLOCK - START
        for b in lib[o:o + m].tolist():
            s = (s * 214013 + 2531011) & 0xffffffff; p = s >> 16 & 32767; s = (s * 214013 + 2531011) & 0xffffffff; q = s >> 16 & 32767
            r = (F(p) / F(32767) - F(.5)) + (F(q) / F(32767) - F(.5)); x = F((b - 128) * 256)
            for c, z in zip(COEF, e): x = x + z * c
            v = int(np.rint(x + r)); e = [x - F(v)] + e[:4]; out.append(max(v, -32768))
        k += 1
    return np.array(out[-count:] if first % BLOCK == 0 else out[first - first // BLOCK * BLOCK:][:count])
def alaw(b): c = b ^ 0x55; g = c >> 4 & 7; m = c & 15; v = 2 * m + 1 if g == 0 else 2 * m + 33 << g - 1; return (v if c & 128 else -v) / 4096
A = np.array([alaw(b) for b in range(256)]); heights = lambda v: A[np.stack([v & 255, v >> 8 & 255], 1).ravel()]
def band(x): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / 360); X[(f < 12) | (f > 160)] = 0; return np.fft.irfft(X, len(x))[200:-200]
like = lambda a, b: float(a @ b / np.sqrt((a @ a) * (b @ b)))
if __name__ == "__main__":
    PLACE = {3: 1810548, 1: 6527445, 15: 11244341, 12: 15961237, 8: 20678133, 0: 28143578, 13: 42294341, 4: 47011237, 9: 56445030}; lib = np.memmap(sys.argv[1], "u1", "r"); N = int(sys.argv[3]); n = 5400
    for t in map(float, sys.argv[4:]):
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-t", "31", "-i", sys.argv[2], "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", "5760", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")
        c = START + PLACE[N] + int(t * 180) - 7; w = (lib[c - START - 20:c - START + n + 20].astype(int) - 128) * 256; best = max((like(band(heights(w[j:j + n])), band(x[p::16][:2 * n])), j, p) for j in range(41) for p in range(0, 32)if len(x[p::16]) >= 2 * n); _, j, p = best; f = c - 20 + j; v = band(x[p::16][:2 * n]); q = band(heights(w[j:j + n])); g = (v @ q) / (q @ q); rest = v / g - q; r = []
        for seed, late, one in ((SEED, 0, 0), (SEED, 1, 0), (SEED, 0, 1), (1, 0, 0)):
            z = wav(lib, f - one, n, seed, late); z = np.maximum(w[j:j + n] + (z - np.maximum((lib[f - one - START:f - one - START + n].astype(int) - 128) * 256, -32768)), -32768); d = band(heights(z)) - q; r.append(like(d, rest))
        k = band(heights(wav(lib, f, n, SEED))); print(f"LOCUS {N}, second {t:.0f}, library byte {f - START:,}: sound without noise {best[0]:.4f}, with the predicted noise {like(k, v):.4f} | the noise's own part {r[0]:.3f}; next draw {r[1]:.3f}, next value {r[2]:.3f}, start 1 {r[3]:.3f}", flush=True)
