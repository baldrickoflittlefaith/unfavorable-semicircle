"""Draws the nine Hearthstone icons held in the left channel of the video LOCK. Needs Python 3 with numpy, and ffmpeg.
  python3 read_lock_icon.py VIDEO      writes lock-icon-256.ppm down to lock-icon-16.ppm in the current folder (any picture program opens them, or: ffmpeg -i X.ppm X.png)
The start, 1.218 s, was found by laying the real icon along the sound; everything after that uses LOCK alone."""
import subprocess, sys
import numpy as np

# 1. The first 372 seconds of the left channel, 48,000 numbers a second
sound = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-t", "372", "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
sound = np.frombuffer(sound, "<f4").astype(float)

BYTE = 32                                              # sound samples to one byte of the file
place = 58480                                          # first sample of the largest picture, 1.218 s
for n in (256, 192, 128, 96, 64, 48, 32, 24, 16):
    # 2. One average for each byte. A pixel is four bytes; read backwards they are see-through, red, green, blue
    b = sound[place:place + n * n * 4 * BYTE].reshape(n, n, 4, BYTE).mean(3)
    # 3. Each colour is its height above the see-through byte of the same pixel, which stands for 255. Then undo the mirroring
    colour = (b[..., 1:] - b[..., :1])[:, ::-1]
    # 4. One brightness scale for the whole picture
    low, high = np.percentile(colour, (4, 96))
    picture = (np.clip((colour - low) / (high - low), 0, 1) * 255).astype(np.uint8)
    with open(f"lock-icon-{n}.ppm", "wb") as f: f.write(b"P6 %d %d 255\n" % (n, n) + picture.tobytes())
    print(f"{n:3} pixels: {place / 48000:7.2f} to {(place + n * n * 4 * BYTE) / 48000:7.2f} s")
    # 5. The next picture: past the pixels, this picture's header of 40 bytes, and the next one's mask, one bit a pixel in rows of whole 4 bytes
    m = {256: 192, 192: 128, 128: 96, 96: 64, 64: 48, 48: 32, 32: 24, 24: 16}.get(n)
    if m: place += (n * n * 4 + 40 + m * -(-m // 32) * 4) * BYTE
