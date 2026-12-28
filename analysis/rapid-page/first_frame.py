"""Is RAPID's extra frame its first one? Compares every shown frame of the video with the next, pixel by pixel, and does the same for the start of other videos.
Run from the project folder: nice python3 -I analysis/rapid-page/first_frame.py > analysis/rapid-page/first_frame.txt        (numpy and ffmpeg, about a minute)"""
import glob, subprocess, numpy as np
def frames(f, n=None, size=2500, thr="2"):
    p = subprocess.Popen(["nice", "ffmpeg", "-v", "error", "-threads", thr, "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough"] + (["-frames:v", str(n)] if n else []) + ["-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    while b := p.stdout.read(size * 1000): yield np.frombuffer(b, np.uint8).reshape(-1, size).astype(np.int16)
f = glob.glob("one-offs/second-channel/*RAPID*.webm")[0]; same = []; mid = []; last = None; n = 0
for a in frames(f):
    if last is not None: a = np.concatenate([last, a]); n -= 1
    same.append(np.abs(np.diff(a, axis=0)).max(1)); mid.append(np.median(a, 1)[(1 if last is not None else 0):]); n += len(a); last = a[-1:]
d = np.concatenate(same); m = np.concatenate(mid); k = np.flatnonzero(d == 0)
print("frames shown:", n, "| pairs of neighbours that are the same in all 2,500 pixels:", len(k), "| the first of them begin at frame", k[:12].tolist())
sm = np.abs(np.diff(m)) <= 2; print("neighbours whose middle value differs by at most 2:", int(sm.sum()), "| largest difference of one pixel between them, 1st, 10th, 50th percentile:", np.percentile(d[sm], [1, 10, 50]).tolist())
w = (np.abs(m[:-1] - m[1:]) <= 2) & (m[:-1] > 250); print("of these, white ones:", int(w.sum()), "| exactly the same:", int((d[w] == 0).sum()))
g = np.fromfile("viewer/composites/one-offs/rapid.rgb", np.uint8).reshape(-1, 3).max(1)
print("\nThe bar in the picture, 500 wide. Rows where columns 2 to 76 are over 60 in nine places of ten; how often the pixel in each column at its edges is over 60")
for name, s in (("nothing left out", 0), ("first frame left out", 1)):
    p = g[s:s + 250000].reshape(500, 500) > 60; r = np.flatnonzero(p[:, 5:70].mean(1) > .9); print(f"   {name}: {len(r)} rows;", ", ".join(f"column {c}: {p[r, c].sum()}" for c in (499, 0, 1, 75, 76, 77, 78)), "| row 0, columns 0 and 1:", p[0, :2].tolist(), "| last pixel over 60:", bool(p[499, 499]))
print("\nFirst five frames of other videos: largest difference of one pixel between neighbours")
for q in ("one-offs/second-channel/*JALVINSACH*", "one-offs/second-channel/*GOLDEN*", "one-offs/second-channel/*HARVEST*", "one-offs/second-channel/*STEM*", "one-offs/second-channel/*DIAGONAL*", "one-offs/second-channel/*CRIMP*"):
    for v in sorted(glob.glob(q))[:1]:
        w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", v], capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2])
        a = next(frames(v, 6, w * h)); print("  ", v.split("/")[-1], f"{w} x {h}:", np.abs(np.diff(a, axis=0)).max(1).tolist())
