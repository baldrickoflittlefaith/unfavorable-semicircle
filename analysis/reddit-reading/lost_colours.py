"""T2: were BRILL 39517 to 39600 white, orange and yellow? The picture of 2022 against a witness of 26 February 2016.
nice PYTHON -B analysis/reddit-reading/lost_colours.py > analysis/reddit-reading/lost_colours.txt"""
import numpy as np, colorsys
from PIL import Image
im = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).reshape(-1, 3)
h = np.array([colorsys.rgb_to_hsv(*(p / 255)) for p in im[:50000]])
vivid = (im[:50000].max(1) >= 150) & ((h[:, 1] < .25) | ((h[:, 0] * 360 >= 15) & (h[:, 0] * 360 <= 65) & (h[:, 1] >= .3)))
A, B = 29274, 40220
def share(a, b, name):
    n = b - a + 1; c = np.convolve(vivid[A:B + 1], np.ones(n), "valid") / n; s = vivid[a:b + 1].mean()
    print(f"{name}: numbers {a} to {b}, vivid {s:.2f}; all windows of this length: middle {np.median(c):.2f}, 90% {np.percentile(c, 90):.2f}, 95% {np.percentile(c, 95):.2f}, highest {c.max():.2f} from {A + c.argmax()}; as high or higher: {(c >= s).mean():.3f}")
    print("   average colour", im[a:b + 1].mean(0).round().astype(int).tolist(), "; 40 before", im[a - 40:a].mean(0).round().astype(int).tolist(), "vivid", vivid[a - 40:a].mean().round(2), "; 40 after", im[b + 1:b + 41].mean(0).round().astype(int).tolist(), "vivid", vivid[b + 1:b + 41].mean().round(2))
share(39517, 39600, "first batch")
T = {39000: 8 * 3600 + 16 * 60 + 47, 39517: 11 * 3600 + 27 * 60 + 29, 39600: 11 * 3600 + 57 * 60 + 42, 40218: 15 * 3600 + 49 * 60 + 13, 40220: 15 * 3600 + 49 * 60 + 48}
k = sorted(T); print("seconds for each number between the known times:", [f"{a}-{b}: {(T[b] - T[a]) / (b - a):.2f}" for a, b in zip(k, k[1:])])
r = (T[40220] - T[39000]) / 1220; n = [39000 - (T[39000] - t) / r for t in (5 * 3600 + 4 * 60 + 7, 5 * 3600 + 43 * 60 + 51)]
share(round(n[0]), round(n[1]), "second batch, numbers calculated from the clock")
for row in range(29, 41):
    q = vivid[row * 1000:(row + 1) * 1000]; e = np.flatnonzero(np.convolve(q, np.ones(40), "valid") >= 30); print("row", row, "vivid", q.mean().round(3), "; stretches of 40 with 30 vivid, first and last start:", (int(e[0]), int(e[-1]) + 39) if len(e) else "none")
a = np.repeat(np.repeat(im[29000:41000].reshape(12, 1000, 3), 12, 0), 2, 1).copy()
for x0, x1, y in ((517, 600, 10), (round(n[0]) % 1000, round(n[1]) % 1000, 9)): a[y * 12:y * 12 + 2, x0 * 2:x1 * 2] = (255, 0, 255); a[y * 12 + 10:y * 12 + 12, x0 * 2:x1 * 2] = (255, 0, 255)
Image.fromarray(a[:, 600:1600]).save("analysis/reddit-reading/lost-colours.png")
