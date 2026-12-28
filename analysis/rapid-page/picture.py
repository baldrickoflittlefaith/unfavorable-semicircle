import glob, subprocess
import numpy as np
from PIL import Image
video = glob.glob("one-offs/second-channel/*RAPID*.webm")[0]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-fps_mode", "passthrough",
                      "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE).stdout
frames = np.frombuffer(raw, np.uint8).reshape(-1, 2500)
print(len(frames), "frames; frame 0 equals frame 1:", (frames[0] == frames[1]).all())
picture = np.concatenate([np.median(frames[i:i + 5000], axis=1) for i in range(1, len(frames), 5000)])
Image.fromarray(picture.astype(np.uint8).reshape(500, 500)).save("rapid.png")
