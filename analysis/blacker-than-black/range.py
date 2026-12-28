"""TaranLMG's idea (2021): video keeps brightness 16 to 235; anything outside is in the file but looks plain black or white. Is a picture hidden there?
Reads the raw brightness of 40 frames spread over each video, without the usual stretch. Prints how many pixels lie outside 16 to 235, how far out, and
whether they always sit in the same place (steady: likeness of the first 20 frames' map with the last 20). Run: python3 -I analysis/blacker-than-black/range.py"""
import glob, os, subprocess
import numpy as np
for f in sorted(glob.glob("one-offs/*-channel/*.webm") + glob.glob("one-offs/second-channel/SQEN.mp4") + glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*[A-Z] 0-*.webm")):
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,color_range:format=duration", "-of", "default=nw=1:nk=1", f], capture_output=True, text=True).stdout.split()
    w, h, D = int(p[0]), int(p[1]), float(p[-1]); Y = []
    for t in np.linspace(.02, .95, 40) * D:
        r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], capture_output=True).stdout[:w * h]
        if len(r) == w * h: Y.append(np.frombuffer(r, np.uint8).reshape(h, w))
    if len(Y) < 4: print(os.path.basename(f), "too few frames read", len(Y)); continue
    Y = np.array(Y); out = []
    for name, m in (("below 16", Y < 16), ("above 235", Y > 235)):
        k = len(Y) // 2; a, b = m[:k].mean(0).ravel(), m[k:].mean(0).ravel()
        out.append("%s %.3f%% (steady %s)" % (name, 100 * m.mean(), "%.2f" % np.corrcoef(a, b)[0, 1] if a.std() and b.std() else "-"))
    print(os.path.basename(f)[:26], f"{w}x{h}", len(Y), "frames | lowest", Y.min(), "highest", Y.max(), "|", " | ".join(out), flush=True)
