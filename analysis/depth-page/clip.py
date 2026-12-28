"""clip.py: how one clip becomes four pixels (clip-to-picture.png), from the long joined video. Run from the project folder: nice PYTHON -I -B analysis/depth-page/clip.py > analysis/depth-page/clip.txt      needs numpy, Pillow, matplotlib, ffmpeg"""
import csv, subprocess, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from PIL import Image
V = "one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4"; N = 6567; BG, INK, DIM, BLUE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced"
t0 = [float(r["start_seconds"]) for r in csv.DictReader(open("analysis/depth/clips.tsv"), delimiter="\t") if r["file"] == "long" and r["depth_number"] == str(N)][0]
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(t0-1/60), "-i", V, "-frames:v", "69", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, check=True).stdout
f = np.frombuffer(raw, "u1").reshape(69, 128, 128, 3); sq = f[:, 38:88, 38:88]; med = np.median(sq.reshape(69, -1, 3), 1).astype(int)
cut = [0]+[i for i in range(1, 69) if np.abs(sq[i].astype(int)-sq[i-1]).max(2).mean() > 1]+[69]; print("DEPTH", N, "starts at", t0, "s in the joined video; pictures begin at frames", cut)
im = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGB")); r, c = N*4//700, N*4 % 700
for k in range(4): print(f"picture {k+1}: middle color {med[cut[k]+3].tolist()}, composite row {r+1}, column {c+k+1}: {im[r, c+k].tolist()}")
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 27, "text.color": INK, "figure.facecolor": BG, "savefig.facecolor": BG}); fig = plt.figure(figsize=(10, 9.1))
def ax(*b): a = fig.add_axes(b); a.set_xticks([]); a.set_yticks([]); [s.set_color(DIM) for s in a.spines.values()]; return a
fig.text(.02, .963, f"DEPTH {N}: one clip, four colors", va="center")
for k in range(4):
    x = .02+k*.245; ax(x, .675, .225, .225*10/9.1).imshow(sq[cut[k]+5], interpolation="nearest"); n = cut[k+1]-cut[k]; fig.text(x+.1125, .64, f"{n} frames", ha="center", va="center", color=DIM)
fig.text(.02, .565, f"Their place: row {r+1}, columns {c+1} to {c+4}", va="center")
y0, y1, x0, x1 = r-11, r+8, c-20, c+24; a = ax(.02, .02, .96, .96*19/44*10/9.1); a.imshow(im[y0:y1, x0:x1], interpolation="nearest", extent=[0, 44, 19, 0]); a.add_patch(plt.Rectangle((19.8, 10.8), 4.4, 1.4, fill=False, ec=BLUE, lw=8)); fig.savefig("analysis/depth-page/clip-to-picture.png", dpi=100)
