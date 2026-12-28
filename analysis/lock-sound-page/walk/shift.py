"""By how much is the icon above the voice late? The rows heard before the voice, compared with the iPhone icon at every delay, in steps of 4 samples (32 are a byte).
  nice python3 -B analysis/lock-sound-page/walk/shift.py LOCK.f32 > analysis/lock-sound-page/walk/shift.txt"""
import sys, numpy as np
from PIL import Image
S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); cor = lambda a, b: float(np.corrcoef(a.ravel(), b.ravel())[0, 1])
icon = np.asarray(Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("RGB").resize((256, 256), 1), float)
def read(r0, r1, late):
    a = 58480 + r0 * 32768 + late; q = np.asarray(S[a:a + (r1 - r0) * 32768, 0], float).reshape(r1 - r0, 256, 4, 32).mean(3); return (q[..., 1:] - q[..., :1])[:, ::-1]
for name, r0, r1 in (("rows 8 to 35, 6.7 to 25.8 s, before the voice", 8, 36), ("rows 52 to 100, 36.7 to 70.2 s, after it", 52, 101)):
    c = {l: cor(read(r0, r1, l), icon[r0:r1]) for l in range(-256 * 128 // 2, 256 * 128 // 2, 4)}; b = max(c, key=c.get); far = max(v for l, v in c.items() if abs(l - b) > 256)
    print(f"{name}: best when read {b} samples later = {b / 32:.2f} bytes = {b / 48000:.3f} s, likeness {c[b]:.2f}; best more than 2 pixels away {far:.2f}; without delay {c[0]:.2f}")
    print("   near it:", {l // 32: round(c[l], 2) for l in range(round(b / 32) * 32 - 160, round(b / 32) * 32 + 161, 32) if l in c})
print("row by row (0.683 s each): time, likeness when read 223 bytes later, likeness without delay")
for r in range(32, 56): print(f"   row {r}: {1.218 + r * .68267:6.2f} s  {cor(read(r, r + 1, 223 * 32), icon[r:r + 1]):+.2f}  {cor(read(r, r + 1, 0), icon[r:r + 1]):+.2f}")
print("rows during the voice, every delay from -400 to 700 bytes: best delay and likeness; and the loudness (rms) of left and right")
for r in range(34, 50):
    c = {l: cor(read(r, r + 1, l), icon[r:r + 1]) for l in range(-400 * 32, 700 * 32, 8)}; b = max(c, key=c.get); a = 58480 + r * 32768; v = np.asarray(S[a:a + 32768], float)
    print(f"   row {r}: {a / 48000:6.2f} s  {b / 32:+7.2f} bytes {c[b]:.2f}   rms {v[:, 0].std():.3f} {v[:, 1].std():.3f}")
print("loudness of the left side in tenths of a second, 25.5 to 34.5 s:"); print("  ", [round(float(np.asarray(S[int(t * 4800):int((t + 1) * 4800), 0], float).std()), 2) for t in range(255, 345)])
e = np.asarray(S[int(25.5 * 48000):int(34.5 * 48000), 0], float); f = np.abs(np.fft.rfft(e.reshape(-1, 4800) * np.hanning(4800))); print("strength at 375 Hz, the icon's pixel rhythm, in the same tenths:"); print("  ", np.round(f[:, 37:39].mean(1), 0).astype(int).tolist())
