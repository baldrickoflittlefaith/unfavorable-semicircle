"""python figure.py : made.png. Terrain of another year, the same under BRING's own noise at three strengths, and BRING; each as smoothed for the search (LO 1.5 less HI 6) below."""
from made import *; from PIL import ImageDraw
s = 32.; p = place(5, s); t = cut("s2cloudless_3857", *p); n = moved(5); a, m = bring(); u = lambda v: np.clip(127 + 60 * z(v), 0, 255)
cols = [("terrain alone", t)] + [("terrain %d%%" % (100 * v), mix(t, n, v, "sum")) for v in (.35, .1, .05)] + [("BRING", a)]; e = 2; g = 10; im = Image.new("RGB", (5 * (147 * e + g) + g, 2 * (147 * e + g) + 40), (20, 20, 20)); d = ImageDraw.Draw(im)
for i, (nm, v) in enumerate(cols):
    mk = np.ones_like(MASK) if i == 0 else MASK; q = Picture(v, mk, 1.5, 6); top = v if i else v; top = np.where(mk, v, (np.roll(v, 1, 1))); x = g + i * (147 * e + g); d.text((x, 10), nm, fill=(230, 230, 230))
    for j, w in enumerate((top, q.b)): im.paste(Image.fromarray(u(w).astype(np.uint8)).resize((147 * e, 147 * e), 0), (x, 30 + j * (147 * e + g)))
im.save(HERE + "/made.png"); L = near(Picture(cols[2][1], MASK, 1.5, 6), light_map(), *p); print("place", unmerc(*p[:2]), "scale", p[2], "| likeness at 10%:", L[0])
