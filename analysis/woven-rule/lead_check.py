"""Second check, by counting only: share (in 100) of pixels with a channel at exactly 128, and at 255, for each of the four pixel positions (row even/odd, column even/odd) in GOLDEN's panels. One picture: four alike. Woven: one position differs.
   python lead_check.py sources/community-wiki/docs/june_22_GOLDEN_version.png"""
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert("RGB")); print("size", a.shape)
P = {"top left": (0, 370, 0, 370), "bottom left": (390, 670, 0, 370), "bottom right, rows 400-555": (400, 556, 390, 760), "bottom right, rows 565-670": (565, 670, 390, 760)}
for n, (t, b, l, r) in P.items():
    print(n)
    for v in (128, 255):
        s = [(i, j, a[t:b, l:r][(i - t) % 2::2, (j - l) % 2::2]) for i in (0, 1) for j in (0, 1)]
        print("  value", v, "| red, green, blue by position:", " | ".join(f"({i},{j}) " + " ".join(f"{100 * x:5.2f}" for x in (q == v).mean((0, 1))) for i, j, q in s))
