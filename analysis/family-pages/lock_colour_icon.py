"""The Hearthstone icon in colour, from LOCK's sound, with nothing learned from the real icon. One value for each byte (32 samples); in each pixel the see-through byte is
taken as the level of 255 and each colour is its distance below that. The place is the one lock_negative.py found. One stretch of greys for the whole picture and all three colours.
  nice PYTHON -B analysis/family-pages/lock_colour_icon.py LOCK.f32"""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *; from PIL import Image
S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); s = int(round(1.22 * 48000)) - 80; Q = np.asarray(S[s:s + 256 * 256 * 128, 0], float).reshape(256, 256, 4, 32).mean(3)
im = np.asarray(Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("RGB").resize((256, 256), Image.LANCZOS)).astype(float)
c = (Q[..., 1:] - Q[..., :1])[:, ::-1]; r = slice(70, 145)
print("rows 70 to 144, likeness of decoded red, green, blue (down) to the real icon's red, green, blue (across), 1 is identical:"); print(np.array([[round(float(np.corrcoef(c[r][..., i].ravel(), im[r][..., j].ravel())[0, 1]), 3) for j in range(3)] for i in range(3)]))
print("differences between colours, red less blue: ", round(float(np.corrcoef((c[r][..., 0] - c[r][..., 2]).ravel(), (im[r][..., 0] - im[r][..., 2]).ravel())[0, 1]), 3))
lo, hi = np.percentile(c[r], (1, 99)); f, ax = plt.subplots(1, 2, figsize=(20, 10.8)); f.subplots_adjust(.01, .01, .99, .94, .03)
for a, d, t in zip(ax, (((c - lo) / (hi - lo)).clip(0, 1), im / 255), ("From LOCK's sound, in color", "The icon of April 2015")): a.imshow(d, interpolation="nearest"); bare(a); a.set_title(t, loc="left", fontsize=27)
f.savefig("analysis/family-pages/lock-icon-colour.png", dpi=70)
