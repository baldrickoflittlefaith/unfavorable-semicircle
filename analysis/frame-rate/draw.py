"""draw.py: the two kinds of repeat side by side -> two-repeats.png. Six frames of PORT and six of CULLET, as stored, enlarged.
The groups are the first after a tenth of the video in which every one of the six frames has 2 to 8 clear dots on a background of middle brightness, the five changes of PORT are over 12 levels and CULLET's sides over 5.
Run: nice python -B analysis/frame-rate/draw.py DIR"""
import subprocess, sys
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D = sys.argv[1] + "/"; T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐PORT.mp4"
sys.path.insert(0, "analysis/frame-rate"); from rules import steps
def pick(name, place, least):
    m = np.load(D + name); a = (place - 3) % 6
    for s in range(len(m) // 10 // 6 * 6 + a, len(m) - 6, 6):
        g = m[s:s + 6]; q = steps(g)
        if ((g[:, 4] >= 2) & (g[:, 4] <= 8) & (g[:, 0] > 60) & (g[:, 0] < 170)).all() and q[2] < .3 and (np.delete(q, 2) > least).all() and (g[1:, 6] > 0).all(): return s
def frames(path, s): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vf", f"select=between(n\\,{s}\\,{s + 5})", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(6, 50, 50, 3)
BG, INK, DIM, HOT = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#e79a24"; plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
fig = plt.figure(figsize=(15, 9), facecolor=BG); rows = []
for k, (name, path, place, least, title, sub, lab) in enumerate([
    ("one-offs_port.h264.npy", T, 4, 12, "PORT: a change of speed", "The third and fourth frames are one picture shown twice. The dots are the same.", ["", "", "", "shown again", "", ""]),
    ("one-offs_cullet.h264.npy", "one-offs/ot-channel/♐♐CULLET.mp4", 3, 5, "CULLET: a corner sent twice", "Only the color is the same. The dots are new, so these are two pictures.", ["corner 1", "corner 2", "corner 3", "corner 3 again", "corner 4", "corner 1 again"])]):
    s = pick(name, place, least); z = frames(path, s); print(name, "frames", s, "to", s + 5, "| pixels that differ by over 10 between the 3rd and 4th:", int((np.abs(z[3].astype(int) - z[2]).max(2) > 10).sum())); y0 = .53 - .47 * k
    fig.text(.03, y0 + .415, title, fontsize=24, weight="bold", va="center"); fig.text(.03, y0 + .365, sub, fontsize=17, color=DIM, va="center")
    for i in range(6):
        ax = fig.add_axes([.03 + i * .158, y0 + .085, .15, .25]); ax.imshow(z[i], interpolation="nearest"); ax.set_xticks([]); ax.set_yticks([])
        for v in ax.spines.values(): v.set_color(HOT if i in (2, 3) else BG); v.set_linewidth(4)
        ax.set_xlabel(f"frame {s + i:,}" + ("\n" + lab[i] if lab[i] else ""), color=HOT if i in (2, 3) else DIM, fontsize=15)
fig.savefig("analysis/frame-rate/two-repeats.png", dpi=80, facecolor=BG)
