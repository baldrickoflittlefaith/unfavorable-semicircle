"""Marks DEPTH's picture on the whole of HARVEST's (depth-in-harvest.png). Run from the project folder: nice python3 -B analysis/diagrams-sound/depth_in_harvest.py
HARVEST is 750 wide as saved; every 15th column is a repeat and is left out, as in analysis/depth/harvest_exact.py. DEPTH is tomasfra's composite, whose missing clips are see-through."""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *; from PIL import Image
h = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8)[:750 * 700 * 3].reshape(700, 750, 3)[:, ((np.arange(700) + .5) * 750 / 700).astype(int)]
t = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")); ok = t[..., 3] > 0; e = np.abs(t[..., :3].astype(int) - h[:172]).max(2)[ok]
print("DEPTH", t.shape[:2], "| its pixels compared with HARVEST's:", e.size, "| largest difference", e.max(), "of 255")
fig = plt.figure(figsize=(10, 10.9)); ax = fig.add_axes([.02, .015, .96, .96 * 10 / 10.9]); ax.imshow(h, interpolation="nearest"); ax.axis("off"); ax.set_xlim(-6, 705); ax.set_ylim(705, -6)
ax.add_patch(plt.Rectangle((-3, -3), 705, 172 + 4.5, fill=False, ec=BLUE, lw=7)); fig.text(.02, .952, "HARVEST, 700 × 700. The box is DEPTH, 700 × 172", va="center", fontsize=25); fig.savefig(O + "depth-in-harvest.png", dpi=100)
