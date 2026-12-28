"""Draws six neighbouring frames of HARVEST, one of them a repeat (repeat.png). Run from the project's top folder:
nice python3 -B analysis/how-made-page/repeat.py"""
import glob, sys; sys.path.insert(0, "analysis/diagrams-words")
from style import *
A = 112866; v = glob.glob("one-offs/*/*HARVEST*.webm") + glob.glob("one-offs/*/*HARVEST*.mkv") + glob.glob("one-offs/*/*HARVEST*.mp4"); print(v)
r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "2", "-i", v[0], "-map", "0:v:0", "-vf", f"select=between(n\\,{A}\\,{A + 5})", "-fps_mode", "passthrough", "-frames:v", "6", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout
F = np.frombuffer(r, np.uint8).reshape(-1, 50, 50, 3).astype(int); assert len(F) == 6
print("largest difference between one frame and the next:", [int(np.abs(F[i + 1] - F[i]).max()) for i in range(5)])
f, a = canvas(2.85); a.text(20, 30, "HARVEST, six frames in a row, from 2:05:24", va="center", fontsize=27)
for i in range(6):
    x = 20 + i * 162; a.imshow(F[i].astype(np.uint8), extent=(x, x + 150, 212, 62), interpolation="nearest", aspect="auto")
    if i == 2: a.add_patch(plt.Rectangle((x, 62), 150, 150, fill=False, ec=BLUE, lw=6))
    a.text(x + 75, 244, "repeat" if i == 2 else f"{A + i:,}", ha="center", va="center", fontsize=25, color=BLUE if i == 2 else DIM)
a.set_xlim(0, 1000); a.set_ylim(285, 0); f.savefig("analysis/how-made-page/repeat.png", dpi=100, pil_kwargs={"optimize": True})
