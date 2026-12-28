"""Makes the 3D model of POINT from its clips. Needs Python with numpy, and ffmpeg.
python3 point_shape.py FOLDER point-positions.csv POINT_composite.full.png
FOLDER holds the clips. The list says which number each clip has. The picture, by the community, has the colours of the clips that are lost;
without it only the second part of the model is made. Writes POINT.obj, the faces for 3D programs, and POINT.pgm, a shaded picture."""
import csv, os, subprocess, sys
import numpy as np

def ffmpeg(*options):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", *options, "-"], capture_output=True, check=True).stdout, np.uint8)

# 1. The clips. A frame becomes one colour, the average of its middle part. Each colour lasts three frames, and the second of them is taken.
folder, table = sys.argv[1], list(csv.DictReader(open(sys.argv[2], encoding="utf-8")))
NUMBERS = 5819                                                      # 0 to 5818
colours = np.full((NUMBERS, 44, 3), np.nan)
change = np.zeros(3)
for row in table:
    frames = ffmpeg("-i", os.path.join(folder, row["file"]), "-vf", "crop=iw/2:ih/2,scale=1:1:flags=area,format=rgb24", "-f", "rawvideo")
    frames = frames.reshape(132, 3).astype(float)
    step = np.abs(np.diff(frames, axis=0)).max(axis=1)
    change += [step[k::3].mean() / len(table) for k in range(3)]
    colours[int(row["position"])] = frames[1::3]
print(len(table), "clips; average change after the 1st, 2nd and 3rd frame of three:", *change.round(2))

# 2. The picture. It has one pixel for each colour, 44 to a number, and is empty where a number is missing.
if len(sys.argv) > 3:
    pixels = ffmpeg("-i", sys.argv[3], "-pix_fmt", "rgba", "-f", "rawvideo").reshape(-1, 4)[:NUMBERS * 44].reshape(NUMBERS, 44, 4)
    known = pixels[:, :, 3].min(axis=1) > 0
    both = known & ~np.isnan(colours[:, 0, 0])
    apart = np.abs(colours[both] - pixels[both][:, :, :3]).max(axis=2)
    print("clip and picture differ by one level at most in %.1f%% of %d colours" % (100 * (apart <= 1).mean(), apart.size))
    print("numbers without a clip in the picture:", *np.flatnonzero(~known))
    colours[known] = pixels[known][:, :, :3]                        # the picture lost less to compression than the saved clips
places = colours.reshape(-1, 3)                                     # one long list

# 3. Six colours are one face: corners 1, 2, 3, 3, 4, 1. Beginning at another place must fail.
def equal(a, b):
    return np.abs(a - b).max(axis=1) <= 1
for start in range(6):
    six = places[start:start + (len(places) - start) // 6 * 6].reshape(-1, 6, 3)
    six = six[~np.isnan(six).any(axis=(1, 2))]
    print("groups of six from colour %d: 3rd = 4th and 1st = 6th in %.1f%%" % (start, 100 * (equal(six[:, 2], six[:, 3]) & equal(six[:, 0], six[:, 5])).mean()))
faces = places[:len(places) // 6 * 6].reshape(-1, 6, 3)[:, [0, 1, 2, 4]]

# 4. Sixteen faces are one larger face: a jump follows every 16th.
step = np.linalg.norm(np.diff(faces.mean(axis=1), axis=0), axis=1)
usual = [np.nanmedian(step[k::16]) for k in range(16)]
print("step to the next face: %.1f after the 16th, %.1f to %.1f after the others" % (usual[15], min(usual[:15]), max(usual[:15])))
print("%d colours are %d larger faces of 96 colours and %d more" % (len(places), len(places) // 96, len(places) % 96))

# 5. The faces as a file. Red is across, green is up, blue is depth.
whole = ~np.isnan(faces).any(axis=(1, 2))
print(whole.sum(), "faces with all their colours,", (~whole).sum(), "without")
with open("POINT.obj", "w") as f:
    f.writelines("v %.0f %.0f %.0f\n" % tuple(corner) for corner in faces[whole].reshape(-1, 3))
    f.writelines("f %d %d %d %d\n" % (i, i + 1, i + 2, i + 3) for i in range(1, 4 * whole.sum(), 4))

# 6. A picture: the model is turned by 35 degrees and tilted by 24. Each face is filled with 12 x 12 dots, and the nearest are drawn last.
#    The 16 small faces of a larger one share one shade, which hides part of the roughness.
turn, tilt = np.radians(-35), np.radians(24)
across = np.array([np.cos(turn), 0, np.sin(turn)])
away = np.array([np.sin(turn) * np.cos(tilt), -np.sin(tilt), -np.cos(turn) * np.cos(tilt)])
view = np.stack([across, np.cross(across, away), away], axis=1)
corners = (faces[whole] - [122, 112, 95]) @ view
slope = np.cross(corners[:, 2] - corners[:, 0], corners[:, 3] - corners[:, 1])
slope /= np.linalg.norm(slope, axis=1, keepdims=True) + 1e-9
larger = np.flatnonzero(whole) // 16
slope = np.stack([np.bincount(larger, slope[:, k]) for k in range(3)], axis=1)[larger]
light = 35 + 220 * np.abs(slope @ [0.48, 0.64, 0.6]) / (np.linalg.norm(slope, axis=1) + 1e-9)
s, t = (np.mgrid[0:12, 0:12].reshape(2, 1, -1, 1) + 0.5) / 12
a, b, c, d = corners.transpose(1, 0, 2)[:, :, None]
dots = ((a * (1 - s) + d * s) * (1 - t) + (b * (1 - s) + c * s) * t).reshape(-1, 3)
order = np.argsort(-dots[:, 2])
column, line = (400 + 3.2 * dots[order, 0]).astype(int), (380 - 3.2 * dots[order, 1]).astype(int)
inside = (column >= 0) & (column < 800) & (line >= 0) & (line < 760)
picture = np.full((760, 800), 12, np.uint8)
picture[line[inside], column[inside]] = np.repeat(light, 144)[order][inside]
with open("POINT.pgm", "wb") as f:
    f.write(b"P5 800 760 255\n" + picture.tobytes())
