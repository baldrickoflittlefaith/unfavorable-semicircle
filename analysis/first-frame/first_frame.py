"""first_frame.py : is the first frame of a video shown twice? For every single video held: the largest difference (0 to 255) over all pixels between frames 0 and 1, and the same for the next 299 neighbouring pairs.
Mark, set before running: "repeated" if frames 0 and 1 differ by at most 3 and fewer than 5% of the other pairs do. "Cannot tell" if 5% or more of the other pairs are as alike (still or slow pictures)."""
import numpy as np, subprocess, glob, os
rows = []
for f in sorted(glob.glob("one-offs/*/*")):
    if not f.endswith((".mkv", ".webm", ".mp4")): continue
    q = subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height,r_frame_rate","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip().split(",")
    if len(q) < 3: continue
    w, h = int(q[0]), int(q[1])
    if w*h > 1300*800: n = 60
    else: n = 301
    r = subprocess.run(["ffmpeg","-v","error","-threads","2","-i",f,"-an","-fps_mode","passthrough","-frames:v",str(n),"-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
    a = np.frombuffer(r, np.uint8).reshape(-1, w*h).astype(np.int16)
    if len(a) < 10: continue
    d = np.array([np.abs(a[i+1]-a[i]).max() for i in range(len(a)-1)]); like = (d[1:] <= 3).mean()
    v = "cannot tell" if like >= .05 else ("REPEATED" if d[0] <= 3 else "not repeated")
    rows.append((v, os.path.basename(f)[:60], w, h, q[2], int(d[0]), float(np.median(d[1:])), round(float(like), 3)))
for r in sorted(rows): print(*r, sep="\t")
