"""GOLDEN's text band in the 2022 picture and in the video, side by side, large."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from common import *
A = np.asarray(Image.open(DOCS + "/june_22_GOLDEN_version.png").convert("RGB")).astype(float); V = load([ONE + "/golden.rgb"]).reshape(769, 769, 3); print(A.shape)
for dy in range(-1, 2):
    for dx in range(-1, 2): print(dy, dx, round(float(np.corrcoef(np.roll(A, (dy, dx), (0, 1)).mean(-1).ravel(), V.mean(-1).ravel())[0, 1]), 3), end="; ")
r = slice(356, 376); o = [np.concatenate([a[r, 384 + 128 * i:384 + 128 * (i + 1)] / 255 for a in (A, V)] + [np.abs(A - V)[r, 384 + 128 * i:384 + 128 * (i + 1)] / 255]) for i in range(3)]
o = [np.pad(a, ((0, 4), (0, 0), (0, 0)), constant_values=.5) for a in o]; save(np.concatenate(o), OUT + "/golden-text-band-2022-video-difference.png", 12)
b = A[r, 384:]; print("\ndistinct colours", np.unique(b.reshape(-1, 3), axis=0, return_counts=True)[1].size)
for y in range(358, 374): print(y, "".join("#" if v > 60 else "." for v in A[y, 384:384 + 160].max(-1)))
