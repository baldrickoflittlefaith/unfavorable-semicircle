"""Makes the 3D object of CULLET from its video, and reads a few lines of its sound. Needs Python with numpy, and ffmpeg.
python3 cullet_shape.py VIDEO      writes CULLET.obj, the faces, and CULLET.pgm, a shaded picture"""
import subprocess, sys
import numpy as np

def ffmpeg(*options):
    return subprocess.run(["ffmpeg", "-v", "error", *options, "-"], capture_output=True, check=True).stdout

# 1. One colour for each frame, and one face for every six frames: corners 1, 2, 3, 3, 4, 1.
video = sys.argv[1]
raw = ffmpeg("-i", video, "-fps_mode", "passthrough", "-vf", "scale=8:8:flags=area+accurate_rnd+full_chroma_int", "-pix_fmt", "rgb24", "-f", "rawvideo")
colours = np.concatenate([part.reshape(-1, 64, 3).mean(axis=1).round() for part in np.split(
    np.frombuffer(raw, np.uint8), range(19200000, len(raw), 19200000))])
six = colours[:len(colours) // 6 * 6].reshape(-1, 6, 3)
print(len(colours), "frames,", len(six), "faces")
print("average distance, places 1-2, 2-3, 3-4, 4-5, 5-6, 6-1 of a group:",
      *[np.linalg.norm(six[:, k] - six[:, (k + 1) % 6], axis=1).mean().round(2) for k in range(6)])
faces = np.stack([(six[:, 0] + six[:, 5]) / 2, six[:, 1], (six[:, 2] + six[:, 3]) / 2, six[:, 4]], axis=1)

# 2. The faces as a file for 3D programs: red is across, green is up, blue is depth.
with open("CULLET.obj", "w") as f:
    f.writelines("v %.1f %.1f %.1f\n" % tuple(corner) for corner in faces.reshape(-1, 3))
    f.writelines("f %d %d %d %d\n" % (i, i + 1, i + 2, i + 3) for i in range(1, 4 * len(faces), 4))

# 3. A picture: the object is turned by 35 degrees and tilted by 40. Each face is filled with 12 x 12 dots.
#    Each run of 16 faces shares one shade, which hides part of the roughness.
turn, tilt = np.radians(35), np.radians(40)
across = np.array([np.cos(turn), 0, np.sin(turn)])
away = np.array([-np.sin(turn) * np.cos(tilt), -np.sin(tilt), np.cos(turn) * np.cos(tilt)])
view = np.stack([across, np.cross(away, across), away], axis=1)
corners = (faces - np.median(faces, axis=(0, 1))) @ view
slope = np.cross(corners[:, 2] - corners[:, 0], corners[:, 3] - corners[:, 1])
slope /= np.linalg.norm(slope, axis=1, keepdims=True) + 1e-9
slope = slope.reshape(-1, 16, 3).mean(axis=1)                      # 86,880 faces are 5,430 runs of 16
light = 40 + 215 * np.abs(slope @ [0.48, 0.64, 0.6]) / (np.linalg.norm(slope, axis=1) + 1e-9)
s, t = (np.mgrid[0:12, 0:12].reshape(2, 1, -1, 1) + 0.5) / 12
a, b, c, d = corners.transpose(1, 0, 2)[:, :, None]
dots = ((a * (1 - s) + d * s) * (1 - t) + (b * (1 - s) + c * s) * t).reshape(-1, 3)
order = np.argsort(-dots[:, 2])                                    # the nearest dots are drawn last
column, row = (500 + 3 * dots[order, 0]).astype(int), (300 - 3 * dots[order, 1]).astype(int)
inside = (column >= 0) & (column < 1000) & (row >= 0) & (row < 600)
picture = np.full((600, 1000), 12, np.uint8)
picture[row[inside], column[inside]] = np.repeat(light, 16 * 144)[order][inside]
with open("CULLET.pgm", "wb") as f:
    f.write(b"P5 1000 600 255\n" + picture.tobytes())

# 4. Ten seconds of the sound, from 1:52:03. A character lasts 147 samples; its number is the height of the wave.
sound = np.frombuffer(ffmpeg("-ss", "6723", "-i", video, "-t", "10", "-ac", "1", "-ar", "44100", "-f", "f32le"), "<f4") * 128 + 128
allowed = np.frombuffer(b"0123456789,\r\n", np.uint8)
def nearest(heights):
    apart = np.abs(heights[:, None] - allowed)
    return allowed[apart.argmin(axis=1)], apart.min(axis=1).mean()
start = min(range(147), key=lambda k: nearest(sound[k::147])[1])   # the start at which the heights fit best
text = nearest(sound[start::147])[0].tobytes().decode()
lines = [[int(n) for n in line.split(",")] if line.count(",") == 2 and all(line.split(",")) else [999] * 3
         for line in text.split("\r\n")[1:-1]]
agree = [(np.abs(colours[k:k + len(lines)] - lines).max(axis=1) <= 3).mean() for k in range(len(colours) - len(lines))]
place = int(np.argmax(agree))
print(len(lines), "lines read; they fit best from frame", place, "on: %.1f%% within 3 levels," % (100 * max(agree)),
      "typical place %.1f%%" % (100 * np.median(agree)))
for k in range(12):
    print("sound", *lines[k], "| frame", place + k, *colours[place + k].astype(int))
