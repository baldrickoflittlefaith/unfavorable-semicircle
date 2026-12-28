"""Why does the community's composite of the numbered videos have its colours mirrored, when the videos do not?
Lays the videos out 540.7 wide, blurs both pictures to 5 x 5 blocks, and lists how alike each pair of colour channels is.
Run after compare.py: python3 -I analysis/numbered-brine/community_colours.py"""
import numpy as np
from PIL import Image
import os
C = os.environ.get("NB_CACHE", "/tmp/numbered-brine/")      # made by compare.py
ORDER = "260265 673624 160096 629096 544105 537539 953125 254167 347862 113450".split()
D = "sources/community-wiki/docs/"
v = np.concatenate([np.fromfile(C + n + ".rgb", np.uint8).reshape(-1, 3) for n in ORDER])
w = 540.7; i = np.round(np.arange(100)[:, None] * w).astype(int) + np.arange(538)
ours = Image.fromarray(v[np.minimum(i, len(v) - 1)])
small = lambda im: np.asarray(im.convert("RGB").resize((108, 20), Image.BOX)).astype(float)
for name in ("Numbered_2016-07-12_composite.full.png", "Numbered-color-shifted.png"):
    p = small(Image.open(D + name)); o = small(ours)
    print(name, " ".join("theirs %s/videos %s %+.2f" % (a, b, np.corrcoef(p[..., x].ravel(), o[..., y].ravel())[0, 1]) for x, a in enumerate("RGB") for y, b in enumerate("RGB")))
    print("   average colour: theirs", p.mean((0, 1)).round(), "videos", o.mean((0, 1)).round(), " typical difference: as they are %.1f, red and blue swapped %.1f" % (np.abs(p - o).mean(), np.abs(p[..., ::-1] - o).mean()))
