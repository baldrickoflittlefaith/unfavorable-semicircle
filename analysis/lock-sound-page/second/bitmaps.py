"""Where DOOM3.exe keeps its pictures of 190 and 202 pixels and its icons, and when they are heard in LOCK. Run: python3 -B analysis/lock-sound-page/second/bitmaps.py DOOM3.exe"""
import sys, struct
r = open(sys.argv[1], "rb").read(); clock = lambda b: 2.64 + (len(r) - b) * 32.697826 / 48000; ms = lambda s: f"{int(s // 60)}:{s % 60:05.2f}"; i = 5001216; q = 0
while (i := r.find(b"\x28\0\0\0", i, 5468160)) >= 0:
    w, h, p, bits, comp, size = struct.unpack("<iiHHII", r[i + 4:i + 24])
    if p == 1 and bits in (24, 32) and 16 <= w <= 300 and 16 <= abs(h) <= 400 and comp == 0 and (w in (190, 202) or h == 2 * w):
        icon = h == 2 * w; H = h // 2 if icon else h; row = (w * bits + 31) // 32 * 4; pal = 4 * (1 << bits) if bits <= 8 else 0; a = i + 40 + pal; z = a + row * H; print(f"header at {i}: {w} x {H}, {bits} bits, {row} bytes a row, pixels {a} to {z}, heard {ms(clock(z))} to {ms(clock(a))}")
    i += 1
for t in (130, 410, 450): m = int(4 * 48000 / 32.697826); b = round(len(r) - (t - 2.64) * 48000 / 32.697826 - m); print(f"piece from {t} s: bytes {b} to {b + m}, share of zeros {r[b:b + m].count(0) / m:.2f}")
