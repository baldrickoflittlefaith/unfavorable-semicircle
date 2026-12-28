"""SQEN and RESQEN are one still picture each. tomasfra (Reddit, 4 May 2016) saw that SQEN reads better with its top and bottom halves swapped.
Takes one frame of each, swaps the halves, and measures how well the picture runs on across the middle line and from the bottom edge to the top:
likeness of the two rows that meet there, against the median for neighbouring rows inside. The videos are only read, never written.
Run: python3 -I analysis/sqen-halves/halves.py"""
import io, subprocess
import numpy as np
from PIL import Image

panels = []
for name, file in (("SQEN", "SQEN.mp4"), ("RESQEN", "RESQEN-GG5xjCIIaEE.webm")):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "10", "-i", "one-offs/second-channel/" + file, "-frames:v", "1", "-f", "image2pipe", "-c:v", "ppm", "-"], capture_output=True, check=True).stdout
    a = np.asarray(Image.open(io.BytesIO(raw)).convert("RGB")); g = a.mean(2); h = len(g)

    def like(x, y):
        return np.corrcoef(g[x], g[y])[0, 1] if g[x].std() and g[y].std() else float("nan")

    rows = [(like(i, i + 1), i) for i in range(h - 1)]
    print(name, a.shape, "neighbouring rows, median %.2f | across the middle %.2f | bottom edge to top edge %.2f" % (np.nanmedian([r for r, _ in rows]), like(h // 2 - 1, h // 2), like(h - 1, 0)))
    print("   rows least like the next (likeness, row):", [(round(float(r), 2), i) for r, i in sorted(x for x in rows if x[0] == x[0])[:4]])
    panels += [a, np.concatenate([a[h // 2:], a[:h // 2]])]
im = Image.new("RGB", (4 * 330 - 10, 320), "white")
for i, p in enumerate(panels):
    im.paste(Image.fromarray(p).resize((320, 320), 0), (i * 330, 0))
im.save("analysis/sqen-halves/halves.png")
