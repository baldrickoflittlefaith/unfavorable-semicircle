"""Reads the message in RUN and makes its picture, from the video.
Needs Python with numpy, and ffmpeg.      python3 run_read.py VIDEO      Writes RUN.ppm into the folder in which it is started."""
import subprocess, sys
import numpy as np

# 1. One colour for each frame: ffmpeg reduces the frame to one point, the average of its 2,500.
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "scale=1:1:flags=area:in_color_matrix=bt601",
                      "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
colours = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(int)
print("frames:", len(colours))

# 2. Repeats: how often a frame has the colour of the one before it, for each place in a group of six.
same = np.abs(np.diff(colours, axis=0)).max(axis=1) <= 6
place = np.arange(1, len(colours)) % 6
share = [same[place == p].mean() for p in range(6)]
print("same as the frame before, places 0 to 5:", " ".join("%.1f%%" % (100 * s) for s in share))
pixels = colours[np.arange(len(colours)) % 6 != np.argmax(share)]

# 3. The row length: the brightness of each pixel is compared with that of the pixel 12 to 1,000 places later.
light = pixels.sum(axis=1) - pixels.sum(axis=1).mean()
score = {d: (light[:-d] * light[d:]).sum() / (light ** 2).sum() for d in range(12, 1001)}
print("best row lengths:", ", ".join("%d: %.2f" % (d, score[d]) for d in sorted(score, key=score.get)[:-4:-1]), "| middle one %.2f" % np.median(list(score.values())))
print("pixels: %d = 449 x %g" % (len(pixels), len(pixels) / 449))
with open("RUN.ppm", "wb") as f:
    f.write(b"P6 449 449 255\n" + pixels[:449 * 449].astype(np.uint8).tobytes())

# 4. The message: 20 groups of nine pixels. Eight are black (0) or white (1), the ninth is grey.
text = ""
for k in range(0, 180, 9):
    group = pixels[k:k + 9]
    bits = "".join("1" if p.min() > 200 else "0" if p.max() < 55 else "?" for p in group[:8])
    letter = chr(int(bits, 2)) if "?" not in bits else "?"
    text += letter
    if k < 36: print("pixels %3d to %3d: %s = %3d = %s | then grey %s" % (k + 1, k + 8, bits, int(bits, 2), letter, group[8]))
print(text)
