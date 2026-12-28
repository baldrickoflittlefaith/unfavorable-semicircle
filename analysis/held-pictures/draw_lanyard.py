"""python -B draw_lanyard.py : lanyard-cleaned.png from phase.npz. Same brightness scale throughout, enlarged without smoothing."""
from lib import *
from PIL import Image, ImageDraw, ImageFont
Z = np.load(S / "phase.npz"); P, b = Z["P"], Z["bins"]; K = 4; F = ImageFont.load_default(15); rng = np.random.default_rng(3)
ph = np.floor(__import__("phase").track()).astype(int); n = [int((b == j).sum()) for j in range(10)]; av = [P[b == j].mean(0) for j in range(10)]; one = [P[np.flatnonzero((b == j) & (ph == 8))[0]] for j in range(10)]; rd = [P[rng.choice(291, n[j], replace=False)].mean(0) for j in range(10)]
w = 50 * K + 6; im = Image.new("RGB", (10 * w + 6, 3 * (w + 26) + 6), "white"); d = ImageDraw.Draw(im)
for r, (t, row) in enumerate((("One picture of each tenth of the 1.9-second rhythm, as it is", one), (f"The average of all pictures of the same tenth ({min(n)} to {max(n)} pictures each)", av), ("Control: averages of as many pictures drawn at random", rd))):
    d.text((8, r * (w + 26) + 5), t, "black", F)
    for j, x in enumerate(row): im.paste(Image.fromarray(x.clip(0, 255).astype(np.uint8)).resize((50 * K, 50 * K), 0), (6 + j * w, r * (w + 26) + 26))
im.save(H / "lanyard-cleaned.png"); print(n)
