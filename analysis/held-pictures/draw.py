"""python -B draw.py : delock-slides.png, delock-picture.png, lone-cleaned.png."""
from lib import *
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.load_default(15); up = lambda x, k: Image.fromarray(x.clip(0, 255).astype(np.uint8)).resize((x.shape[1] * k, x.shape[0] * k), 0)
Z = np.load(S / "delock-states.npz"); A, b = Z["A"], Z["b"]; f = load("one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4")
y, x = slice(44, 60), slice(38, 62)                              # the free square in the middle and the space beside it
im = Image.new("RGB", (4 * 250 + 8, 2 * 190 + 8), "white"); d = ImageDraw.Draw(im)
for j, i in enumerate((10, 11, 12, 13)):
    for r, (t, p) in enumerate((("one frame", f[(b[i] + b[i + 1]) // 2].astype(float)), ("average of the state", A[i]))): d.text((8 + j * 250, 4 + r * 190), f"State {i + 1}, {t}", "black", F); im.paste(up(p[y, x] * 4, 10), (8 + j * 250, 24 + r * 190))
im.save(H / "delock-slides.png")
Q = np.load(S / "one.npz"); ok = Q["ok"]; P = (Q["P"] / Q["P"][ok].mean(0) + Q["P2"] / Q["P2"][ok].mean(0)) / 2; o = P * 110; o[~ok] = 128
one = f[2000].astype(float) * 4; im = Image.new("RGB", (100 * 6 + 81 * 9 + 30, 71 * 9 + 40), "white"); d = ImageDraw.Draw(im); d.text((8, 6), "One frame of DELOCK, four times brighter", "black", F); im.paste(up(one, 6), (8, 28)); d.text((622, 6), "The picture under the grid, one square for each cell. Gray: not seen", "black", F); im.paste(up(o, 9), (622, 28)); im.save(H / "delock-picture.png")
K = np.load(S / "clean.npz"); a, c = K["LONE one"].astype(float), K["LONE"]; im = Image.new("RGB", (2 * 330 + 8, 350), "white"); d = ImageDraw.Draw(im)
for j, (t, p) in enumerate((("LONE: one frame, 8 times brighter", a), ("Average of all frames, both copies, 8 times", c))): d.text((8 + j * 330, 5), t, "black", F); im.paste(up(p * 8, 20), (8 + j * 330, 26))
im.save(H / "lone-cleaned.png")
