"""Likeness of the nine groups drawn in set-c.png and set-d.png, read from the pictures themselves. python3 analysis/form-game/lead_check.py"""
import numpy as np; from PIL import Image
for f in "cd":
    a = np.asarray(Image.open(f"analysis/form-game/set-{f}.png").convert("L")).astype(float); s = 4 if f == "c" else 8
    P = [a[y + s // 2:y + 256:s, x + s // 2:x + 512:s].ravel() for y in (22, 302, 582) for x in (8, 528, 1048)]; R = np.corrcoef(P)
    print(f, "steps apart, average likeness:", " ".join(f"{k}: {np.diag(R, k).mean():.3f}" for k in range(1, 9)))
