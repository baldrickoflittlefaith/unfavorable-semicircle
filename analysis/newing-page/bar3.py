"""Draws the hidden picture of a Stabilitory Newing series from the third bar. Needs Python with numpy, and ffmpeg.
python3 bar3.py WIDTH STEP VIDEO...      WIDTH 128, 100 or 365; STEP is the number of frames for which the bars stay still"""
import re, subprocess, sys
import numpy as np

width, step, videos = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:]
videos.sort(key=lambda name: int((re.findall(r"(?:BROTHER|BELT) (\d+)", name) or [0])[-1]))
heights = []
for video in videos:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-fps_mode", "passthrough",
                          "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50)[step // 2::step]
    heights += (frames[:, :38, 2] > 127).sum(axis=1).tolist()      # rows 0 to 37, column 2: the third bar
print(len(heights), "heights; the first ten:", *heights[:10])
picture = (np.array(heights) * 255 // 38).astype(np.uint8).reshape(-1, width)
with open("bar3.pgm", "wb") as f:
    f.write(b"P5 %d %d 255\n" % (width, len(picture)) + picture.tobytes())
