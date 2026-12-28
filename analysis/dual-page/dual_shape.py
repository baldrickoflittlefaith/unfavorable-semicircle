"""Makes the 3D shape of DUAL from its videos. Needs Python with numpy, and ffmpeg.
python3 dual_shape.py VIDEO...      writes DUAL.obj, the triangles, and DUAL.pgm, a picture of the front"""
import re, subprocess, sys
import numpy as np

videos = sorted(sys.argv[1:], key=lambda name: int(re.search(r"DUAL (\d)", name)[1]))
colours = []
for video in videos:                       # ffmpeg averages each frame to one pixel: red, green, blue
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-fps_mode", "passthrough", "-vf", "scale=1:1:flags=area",
                          "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    colours.append(np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(float))
colours = np.concatenate(colours)
points = (colours[0::2] + colours[1::2]) / 2                       # two frames give one point
triangles = points[:len(points) // 3 * 3].reshape(-1, 3, 3)        # three points give one triangle
print(len(colours), "frames,", len(points), "points,", len(triangles), "triangles")

moves = (np.diff(colours, axis=0) ** 2).sum(axis=1)                # squared distance from each frame to the next
moves = moves[:len(moves) // 6 * 6].reshape(-1, 6).mean(axis=0)
print("average squared move after frame 1 to 6 of a group:", *moves.round(2))

low, high = np.percentile(points, [0.02, 99.98], axis=0)
print("size in levels, across, up and back:", *(high - low).round().astype(int))

with open("DUAL.obj", "w") as f:           # across, up, and towards the viewer: blue is lowest at the front
    for red, green, blue in triangles.reshape(-1, 3):
        f.write("v %.1f %.1f %.1f\n" % (255 - red, green, 255 - blue))
    for i in range(1, 3 * len(triangles), 3):
        f.write("f %d %d %d\n" % (i, i + 1, i + 2))

picture = np.zeros((768, 768), np.uint8)   # three pixels a level; the nearest point is the brightest
column, row = ((255 - points[:, 0]) * 3).astype(int), ((255 - points[:, 1]) * 3).astype(int)
for down in range(-3, 4):
    for right in range(-3, 4):
        np.maximum.at(picture, (row + down, column + right), (255 - points[:, 2] * 1.6).astype(np.uint8))
with open("DUAL.pgm", "wb") as f:
    f.write(b"P5 768 768 255\n" + picture.tobytes())
