"""Makes the picture of NODE from the video, reads the two words in it, and compares the first two sounds.
Needs Python with numpy, and ffmpeg.      python3 node_read.py VIDEO      Writes NODE.ppm into the folder in which it is started."""
import subprocess, sys
import numpy as np

def ffmpeg(*before, after=()):
    return subprocess.run(["ffmpeg", "-v", "error", *before, "-i", sys.argv[1], *after, "-"], capture_output=True, check=True).stdout

def likeness(a, b):                      # correlation: 1 identical, 0 unrelated
    return (a * b).sum() / np.sqrt((a ** 2).sum() * (b ** 2).sum())

# 1. One colour for each frame: ffmpeg reduces the frame to one point, the average of its 2,500.
raw = ffmpeg(after=["-fps_mode", "passthrough", "-vf", "scale=1:1:flags=area:in_color_matrix=bt601", "-pix_fmt", "rgb24", "-f", "rawvideo"])
colours = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(int)
print("frames:", len(colours))

# 2. Repeats: how often a frame has the colour of the one before it, for each place in a group of six.
same = np.abs(np.diff(colours, axis=0)).max(axis=1) <= 6
place = np.arange(1, len(colours)) % 6
share = [same[place == p].mean() for p in range(6)]
print("same as the frame before, places 0 to 5:", " ".join("%.1f%%" % (100 * s) for s in share))
pixels = colours[np.arange(len(colours)) % 6 != np.argmax(share)]
print("without the repeats:", len(pixels), "= 699 x", len(pixels) / 699)

# 3. The row length: the list is compared with itself, moved by 12 to 2,100 places.
even = pixels - pixels.mean(axis=0)
score = {d: likeness(even[:-d], even[d:]) for d in range(12, 2101)}
print("best row lengths:", ", ".join("%d: %.3f" % (d, score[d]) for d in sorted(score, key=score.get)[:-4:-1]), "| middle one %.3f" % np.median(list(score.values())))

# 4. The picture.
picture = pixels.reshape(-1, 699, 3)
with open("NODE.ppm", "wb") as f:
    f.write(b"P6 699 %d 255\n" % len(picture) + picture.astype(np.uint8).tobytes())

# 5. The words: groups of eight pixels in rows 1 and 4, each followed by a grey one. White is 1, black is 0.
for row in (1, 4):
    bits = ["1" if p.min() > 200 else "0" if p.max() < 55 else "?" for p in picture[row - 1, :36]]
    groups = ["".join(bits[k:k + 8]) for k in range(0, 36, 9)]
    print("row", row, " ".join(groups), "=", "".join(chr(int(g, 2)) for g in groups))

# 6. The sounds at 8:04 and 20:40: three seconds of the first are laid on every place of four seconds around the second.
def sound(start, seconds):
    return np.frombuffer(ffmpeg("-ss", str(start), after=["-t", str(seconds), "-ac", "1", "-ar", "44100", "-f", "f32le"]), "<f4").astype(float)

first, second = sound(483.8, 3), sound(1239.9, 4)
size = 2 ** 19
for name, piece in (("forwards", first), ("backwards", first[::-1])):
    products = np.fft.irfft(np.fft.rfft(second, size) * np.conj(np.fft.rfft(piece, size)), size)[:len(second) - len(piece) + 1]
    at = np.abs(products).argmax()
    print("8:04 %s on 20:40: likeness %.2f" % (name, abs(likeness(piece, second[at:at + len(piece)]))))
