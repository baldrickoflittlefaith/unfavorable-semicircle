"""Makes the 3D shape and the hidden picture of BREADTH from its videos. Needs Python with numpy, and ffmpeg.
python3 breadth_shape.py BREADTH-0.webm BREADTH-1.webm      BREADTH 0 has to come first
Writes breadth.ply, the shape; breadth-slice.pgm, a cut through its middle; breadth-hues.ppm, the hidden picture."""
import subprocess, sys
import numpy as np

colours = []
for video in sys.argv[1:]:                 # ffmpeg averages each frame to one pixel: red, green, blue
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-fps_mode", "passthrough", "-vf", "scale=1:1:flags=area",
                          "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    colours.append(np.frombuffer(raw, np.uint8).reshape(-1, 3))
every = np.concatenate(colours)

# ---- The shape: red is the position to the side, green in depth, blue the height
points = np.unique(every, axis=0)          # frames of the same colour give the same point
print(len(every), "frames,", len(points), "different colours")
middle = np.median(every, axis=0)
distance = np.linalg.norm(every - middle, axis=1)
print("middle:", *middle.astype(int), "| share of the frames by distance from it, in levels:")
for low, high in ((0, 30), (30, 40), (40, 60), (60, 78), (78, 95), (95, 140)):
    print("  %3d to %3d: %5.1f%%" % (low, high, 100 * np.mean((distance >= low) & (distance < high))))
with open("breadth.ply", "w") as f:
    f.write("ply\nformat ascii 1.0\nelement vertex %d\n" % len(points))
    f.write("".join("property float %s\n" % c for c in "xyz") + "".join("property uchar %s\n" % c for c in ("red", "green", "blue")))
    f.write("end_header\n" + "".join("%d %d %d %d %d %d\n" % (*p, *p) for p in points))
cut = points[abs(points[:, 1] - middle[1]) <= 4]              # a slice 9 levels thick, seen along green
picture = np.zeros((256, 256), np.uint8)
picture[255 - cut[:, 2], cut[:, 0]] = 255
with open("breadth-slice.pgm", "wb") as f:
    f.write(b"P5 768 768 255\n" + picture.repeat(3, 0).repeat(3, 1).tobytes())

# ---- The hidden picture: frame n holds entry (102 n + 414) / 90 of the list, less the 6 before the first ring
frames = colours[0][:258609].astype(float)
entry = (102 * np.arange(len(frames)) + 414) // 90 - 6
low, high = frames.min(axis=1), frames.max(axis=1)
place = (frames - low[:, None]) / np.maximum(high - low, 1)[:, None]     # 0 for the smallest number, 1 for the largest
clear = (high - low > 20) & (np.minimum(place, 1 - place).max(axis=1) < 0.15) & (entry >= 0)
hue = np.zeros(293088, int)                                              # 0: cannot be read
hue[entry[clear]] = (place[clear] > 0.5) @ [1, 2, 4]                     # 1 red, 2 green, 3 yellow, 4 blue, 5 magenta, 6 cyan


def same(width):                           # how often an entry has the hue of the one below it, in rows of this length
    a, b = hue[:-width], hue[width:]
    return np.mean(a[(a > 0) & (b > 0)] == b[(a > 0) & (b > 0)])


score = {width: same(width) for width in range(100, 4001)}
best = sorted(score, key=score.get)[::-1][:3]
print("equal hues one above the other, best lengths of the rows:")
print("  ", ", ".join("%d: %.1f%%" % (w, 100 * score[w]) for w in best), "| typical: %.1f%%" % (100 * np.median(list(score.values()))))

x, y = entry % 1376, entry // 1376         # column and row in the list, and from them those of the hidden picture
x = ((2 * ((2 * x + 1) * 1370 // 2752) + 1) * 1024) // 2740              # 1,024 columns were made 1,370, and those 1,376
y = (2 * y + 3) * 128 // 428                                             # 128 rows were made 214; the first is missing
votes = np.zeros((128, 1024, 7), int)
np.add.at(votes, (y[clear], x[clear], hue[entry[clear]]), 1)
found = votes.argmax(axis=2)
print("pixels of the hidden picture that get a hue: %.1f%%" % (100 * np.mean(found > 0)))
paint = np.array([[12, 12, 12], [225, 60, 55], [60, 185, 80], [225, 205, 60], [75, 105, 235], [205, 80, 205], [70, 200, 215]], np.uint8)
with open("breadth-hues.ppm", "wb") as f:
    f.write(b"P6 1024 512 255\n" + paint[found].repeat(4, 0).tobytes())  # each row drawn four times
