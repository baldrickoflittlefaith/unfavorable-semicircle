"""The lead's own check, straight from the last video of each series: when does the row of bars change for the last time? python3 -B lead_check.py VIDEO..."""
import sys, subprocess, numpy as np
for f in sys.argv[1:]:
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "default=nk=1:nw=1", f], capture_output=True, text=True).stdout.split(); W, H = int(p[0]), int(p[1]); a, b = map(int, p[2].split("/")); fps = a / b
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:v:0", "-vf", f"fps={a}/{b},scale=50:50:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 50, 50)[:, :38].astype(int)
    h = (y > 128).sum(1); ch = np.flatnonzero((np.abs(np.diff(h, axis=0)) > 1).sum(1) > 8) + 1
    print(f.split("/")[-1][:40], "file %s s, %.3f pictures a second, %d pictures; sets of bars %d; last change at %.2f s; after it the first bar is %d high, the rest %.1f on average" % (p[3], fps, len(y), len(ch) + 1, ch[-1] / fps, h[-1, 0], h[-1, 1:].mean()))
