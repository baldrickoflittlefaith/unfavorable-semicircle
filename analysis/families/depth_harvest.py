"""Is DEPTH's picture the top of HARVEST's? Squeeze HARVEST's first N rows to DEPTH's size and compare, for every N.
Run from the project root: python3 -I analysis/families/depth_harvest.py"""
import numpy as np
from PIL import Image

def norm(a):
    a = a.astype(float)
    return (a - a.mean()) / (a.std() + 1e-9)

raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8)
harvest = Image.fromarray(raw[:750 * 700 * 3].reshape(700, 750, 3)).convert("L")
depth = Image.open("sources/community-wiki/docs/DEPTH_composite.png").convert("RGB").convert("L")
W, H = depth.size
d = np.asarray(depth)
print(f"DEPTH {W} x {H}. HARVEST 750 x 700. 1 is a perfect match.")

def best(target):
    s = [(float((norm(target) * norm(np.asarray(harvest.crop((0, 0, 750, n)).resize((W, H), Image.BOX)))).mean()), n) for n in range(100, 701, 2)]
    return max(s)

print("as it is:          %.3f, using HARVEST's first %d rows" % best(d))
for name, t in (("mirrored", d[:, ::-1]), ("upside down", d[::-1]), ("turned half round", d[::-1, ::-1])):
    print(f"{name + ':':18} %.3f, first %d rows" % best(t))
rng = np.random.default_rng(1)
slid = [best(np.roll(d, (int(rng.integers(20, H - 20)), int(rng.integers(50, W - 50))), (0, 1)))[0] for _ in range(40)]
print(f"slid out of place, 40 times: highest {max(slid):.3f}")
