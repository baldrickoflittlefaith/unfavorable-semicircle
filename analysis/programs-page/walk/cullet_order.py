"""Tests in which order CULLET lists its small faces. Needs Python with numpy, and ffmpeg.
python3 cullet_order.py VIDEO"""
import subprocess, sys
import numpy as np

# 1. The average colour of each frame. Six frames are one small face: corners 1, 2, 3, 3, 4, 1.
run = subprocess.Popen(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-fps_mode", "passthrough", "-vf",
    "scale=8:8:flags=area+accurate_rnd+full_chroma_int", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
parts = []
while part := run.stdout.read(192 * 6 * 4096):
    parts.append(np.frombuffer(part, np.uint8).reshape(-1, 64, 3).mean(axis=1))
colours = np.concatenate(parts)
six = colours[:len(colours) // 6 * 6].reshape(-1, 6, 3)
faces = six[:, [0, 1, 2, 4]]
print(len(colours), "frames,", len(faces), "small faces")

# 2. Five orders in which a square of 8 x 8 small faces can be listed. A corner is a pair of numbers from 0 to 8.
middle = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
def blender():                      # up to version 2.79: a quarter at a time, from the middle outwards, in rows of four
    square = []
    for quarter in range(4):
        def corner(x, y):
            for _ in range(quarter):
                x, y = -y, x        # the next quarter is turned by 90 degrees
            return 4 + x, 4 + y
        square += [[corner(x, -y), corner(x, -y - 1), corner(x + 1, -y - 1), corner(x + 1, -y)] for y in range(4) for x in range(4)]
    return square
def halving(start):                 # each face is cut in four, three times over; "start" says where a small face begins
    square = [[(0, 0), (8, 0), (8, 8), (0, 8)]]
    for _ in range(3):
        smaller = []
        for f in square:
            for k in range(4):
                g = [f[k], middle(f[k], f[(k + 1) % 4]), middle(f[0], f[2]), middle(f[k - 1], f[k])]
                smaller.append(g[-k:] + g[:-k] if start == "same corner" else g)
        square = smaller
    return square
rows = [[(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)] for y in range(8) for x in range(8)]
orders = {"Blender up to 2.79": blender(), "OpenSubdiv": halving("same corner"), "cut in four, corner first": halving("corner"),
          "plain rows": rows, "Blender's, shuffled": [blender()[k] for k in np.random.default_rng(1).permutation(64)]}

# 3. Each order says which of the 256 corners are one point, so which colours must be equal. How far apart are they?
#    The unit is the side of a small face. An order fits a place in the list if the average miss is under a quarter of a side.
side = np.linalg.norm(faces - np.roll(faces, 1, axis=1), axis=2).mean(axis=1)
print("larger faces listed in this order (CULLET has about 1,300), and the smallest miss anywhere:")
for name, order in orders.items():
    points = {}
    number = np.array([points.setdefault(p, len(points)) for f in order for p in f])
    share = np.zeros((81, 256))
    share[number, np.arange(256)] = 1 / np.bincount(number)[number]
    miss = []
    for start in range(0, len(faces) - 63, 16):
        colour = faces[start:start + 64].reshape(256, 3)
        apart = np.linalg.norm(colour - (share @ colour)[number], axis=1).mean()
        miss.append(apart / max(side[start:start + 64].mean(), 0.01))
    found = place = 0
    while place < len(miss):        # a larger face is 64 small ones, or four steps of 16
        fits = miss[place] < 0.25
        found += fits
        place += 4 if fits else 1
    print("   %-26s %5d   %.2f" % (name, found, min(miss)))
