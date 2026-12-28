"""Second check of the icon in LOCK's left channel, using only LOCK: is the 256-pixel copy, made smaller, found again at 192, 128, 96 and 64 pixels?
   ffmpeg -t 380 -i "one-offs/first-channel/…LOCK-P5….webm" -map 0:a -af "pan=mono|c0=c0" -f f32le left.f32
   python lead_check.py left.f32"""
import sys
import numpy as np
x = np.fromfile(sys.argv[1], "f4").astype(float)      # 48,000 a second; one byte of the file lasts 32 samples
cum = np.concatenate([[0], np.cumsum(x)])
def block(at, side):
    i = np.round(at * 48000).astype(int) + 32 * np.arange(side * side * 4 + 1)
    v = np.diff(cum[i]) / 32
    return v.reshape(side, side, 4)
def shrink(im, n):
    c = np.pad(np.cumsum(np.cumsum(im, 0), 1), ((1, 0), (1, 0), (0, 0)))
    e = np.linspace(0, im.shape[0], n + 1); lo = e.astype(int).clip(0, im.shape[0] - 1); f = (e - lo)[:, None, None]
    c = c[lo] * (1 - f) + c[lo + 1] * f
    f = f.reshape(1, -1, 1); c = c[:, lo] * (1 - f) + c[:, lo + 1] * f
    return c[1:, 1:] - c[:-1, 1:] - c[1:, :-1] + c[:-1, :-1]
def like(a, b):
    a, b = a - a.mean((0, 1)), b - b.mean((0, 1))
    return (a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum())
print("lengths and gaps of a Windows icon at 1,500 bytes a second, from the 256 copy's start at 1.22 s")
t, at = 1.22, {}
for n, nxt in zip((256, 192, 128, 96, 64), (192, 128, 96, 64, None)):
    at[n] = t; end = t + n * n * 4 / 1500
    print(f"{n:4} px: {t:7.2f} to {end:7.2f} s")
    if nxt: t = end + (40 + nxt * -(-nxt // 32) * 4) / 1500
big = block(np.float64(1.22), 256)
print("likeness of the shrunken 256 copy to the sound at each place, every byte within 3 s of the forecast")
for n in (192, 128, 96, 64):
    small = shrink(big, n)
    off = np.arange(-4500, 4501)
    r = np.array([like(small, block(at[n] + o / 1500, n)) for o in off])
    k = r.argmax(); far = np.abs(off - off[k]) > 40
    print(f"{n:4} px: best {r[k]:.3f} at {at[n] + off[k] / 1500:.3f} s ({off[k]:+d} bytes from the forecast); best elsewhere {np.abs(r[far]).max():.3f}")
