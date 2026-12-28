"""Three small checks for the page on LOCK. The two programs are only read, never run, and are not kept in the project (addresses: analysis/lock-ico/sources.txt, analysis/lock-icons/sources.txt).
  nice python3 -I -B analysis/lock-page/worked_example.py LOCK.f32 Hearthstone.exe DOOM3.exe > analysis/lock-page/worked_example.txt
LOCK.f32: the sound of LOCK, 48,000 samples a second, two channels, 32-bit numbers. Hearthstone.exe: build 9166. DOOM3.exe: version 1.3.1.
1. Four seconds of the left channel, looked for in the whole of Hearthstone.exe, beside the place calculated from the icon.
2. The zeros at the end of DOOM3.exe, and the second at which they end in LOCK.
3. The second at which the left channel changes, measured from the sound alone."""
import sys, struct, numpy as np
x = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); raw = open(sys.argv[2], "rb").read(); h = np.frombuffer(raw, "u1"); d = np.fromfile(sys.argv[3], "u1")
fast = lambda v: v - np.convolve(v, np.ones(9) / 9, "same")                      # leaves only the quick changes
def sections(b):
    e, = struct.unpack_from("<I", b, 60); n, = struct.unpack_from("<H", b, e + 6); o, = struct.unpack_from("<H", b, e + 20)
    for i in range(n): s = e + 24 + o + 40 * i; z, p = struct.unpack_from("<II", b, s + 16); yield b[s:s + 8].rstrip(b"\0").decode(), p, p + z
print("1. HEARTHSTONE"); print("  bytes", len(h), "| parts (name, first byte, end):", list(sections(raw)))
i = raw.find(struct.pack("<IiiHH", 40, 256, 512, 1, 32)); end = i + 40 + 256 * 256 * 4
print("  the 256-pixel icon: colours from byte", i + 40, "up to", end, "; its last byte is heard at sample 58,480, or", round(58480 / 48000, 3), "s")
top = end + 58480 // 32; print("  so the byte heard at 0:00 would be", top, "; bytes after it, not heard:", len(h) - top, "; byte reached at the end, 1644.74 s:", top - round(1644.74 * 1500))
t, n = 929, 6000; y = fast(np.asarray(x[t * 48000 + 16:t * 48000 + 16 + n * 32, 0], float).reshape(-1, 32).mean(1)); q = y[::-1] - y.mean(); L = 1 << 24
for way, s in (("backwards", q), ("forwards", q[::-1])):
    H = fast(h.astype(float)); c = np.r_[0, np.cumsum(H * H)]; r = np.fft.irfft(np.fft.rfft(H, L) * np.fft.rfft(s, L).conj(), L)[:len(H) - n + 1] / np.sqrt(np.maximum(c[n:] - c[:-n], 1e4) * (s * s).sum())
    k = int(abs(r).argmax()); w = abs(r).copy(); w[max(0, k - 8):k + 9] = 0; print(f"  {t} to {t + 4} s, {way}: best at byte {k}, likeness {r[k]:.2f}; best anywhere else {w.max():.2f}")
print("  calculated:", top, "-", t * 1500, "-", n, "=", top - t * 1500 - n)
print("2. DOOM3.EXE"); z = int(np.flatnonzero(d)[-1]) + 1; at = lambda b: 2.64 + (len(d) - b) * 32.698 / 48000
print("  bytes", len(d), "| parts:", list(sections(d.tobytes()))); print("  every byte from", z, "on is zero:", len(d) - z, "bytes, heard from 2.64 to %.2f s" % at(z), "; byte reached at the end:", round(len(d) - (1644.74 - 2.64) * 48000 / 32.698))
p = list(range(3440000, len(d) - 20000, 60000)); miss = {4220000, 4280000, 4460000, 4640000, 5240000, 5720000, 5780000}; a, b = next((a, b) for m, a, b in sections(d.tobytes()) if m == ".rsrc")
print("  of the 33 stretches found by lead_check.py, wholly outside the part that holds the pictures (.rsrc):", sum(1 for k in p if k not in miss and (k + 20000 <= a or k >= b)), "| shares of zeros in the other 7:", {k: round(float((d[k:k + 20000] == 0).mean()), 2) for k in sorted(miss)})
print("3. THE CHANGE IN THE LEFT CHANNEL (from the sound alone)")   # in the icon's own rhythm the see-through byte is the peak of four; anything at another speed breaks that rhythm
s = np.asarray(x[58480:58480 + 170 * 48000, 0], float); s = s[:len(s) // 6144 * 6144].reshape(-1, 48, 128)          # 48 pixels, 0.128 s, to a row
e = (np.diff(s, axis=2)[:, :, 48:112] ** 2).mean((1, 2)); T = 58480 / 48000 + np.arange(len(e)) * .128; m = T > 40; T, e = T[m], np.log(e[m] + 1e-12)
c = [((e[:j] - e[:j].mean()) ** 2).sum() + ((e[j:] - e[j:].mean()) ** 2).sum() for j in range(20, len(e) - 20)]; j = 20 + int(np.argmin(c)); print("  best single change of level between 40 and 171 s: %.2f s; strength before and after: %.2e, %.2e" % (T[j], np.exp(e[:j].mean()), np.exp(e[j:].mean())))
