"""BRING at 147 x 147: its 10,806 frames are taken as every second pixel of a picture sent at 60 pixels a second and saved at 30.
Run from the project folder: nice python3 -I analysis/second-pages/bring.py   (writes bring.png and prints the checks in bring.txt)
Left: the video's frames, two rows of 73.5 frames side by side (147 wide), as the community drew it. Right: each frame at its place in the true picture;
the places never shown (every second one, like the black squares of a chessboard) are the average of their neighbours."""
import numpy as np
from PIL import Image
x = np.fromfile("viewer/composites/one-offs/bring.rgb", np.uint8).reshape(-1, 3).astype(float); W = 147
def place(speed, W=W, H=W):
    k = np.floor(np.arange(len(x)) * speed / 30 + 1e-9).astype(int); k = k[k < W * H]; g = np.full((H * W, 3), np.nan); g[k] = x[:len(k)]; return g.reshape(H, W, 3), len(k)
def filled(g):
    p = np.pad(g, ((1, 1), (1, 1), (0, 0)), constant_values=np.nan); q = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]])
    with np.errstate(all="ignore"): m = np.nanmean(q, 0)
    return np.where(np.isnan(g), m, g)
g, n = place(60); print("frames", len(x), "| 147 x 147 =", W * W, "pixels, half:", W * W / 2, "| frames used", n, "| frames times 2 divided by 147:", len(x) * 2 / 147)
y = x @ [.299, .587, .114]; v = y - y.mean()
def score(speed, w):                       # likeness of each shown pixel with the shown ones directly below it, or one down and one across
    k = np.floor(np.arange(len(x)) * speed / 30 + 1e-9).astype(int); full = np.full(k[-1] + 3 * w, np.nan); full[k] = v; r = []
    for d in (2 * w,): a, b = full[:-d], full[d:]; ok = ~np.isnan(a + b); r.append(np.corrcoef(a[ok], b[ok])[0, 1])
    return r[0], ok.sum()
print("likeness two rows apart at 60 a second, by width:", " ".join(f"{w}:{score(60, w)[0]:.3f}" for w in range(143, 152)))
sc = 4; left = np.pad(x[:147 * 73], ((0, 0), (0, 0))).reshape(73, 147, 3); f = filled(g)
im = lambda a, s: Image.fromarray(np.nan_to_num(a).clip(0, 255).astype(np.uint8)).resize((a.shape[1] * s, a.shape[0] * s), 0)
C = Image.new("RGB", (147 * sc * 2 + 24, 147 * sc), (12, 12, 12)); C.paste(im(left, sc), (0, 0)); C.paste(im(f, sc), (147 * sc + 24, 0)); C.save("analysis/second-pages/bring.png")
