"The pictures.   PY -B analysis/jalvinsach-whole/figures.py   (writes put-back.png, layers.png, first-row.png)"
import sys; sys.path.insert(0, "analysis/jalvinsach-whole")
from put_back2 import *
from PIL import Image, ImageDraw, ImageFont
import matplotlib, os
F = ImageFont.truetype(os.path.join(matplotlib.get_data_path(), "fonts/ttf/DejaVuSans.ttf"), 30); BG = (12, 12, 12); INK = (232, 232, 232); OUT = "analysis/jalvinsach-whole/"
e = np.load(OUT + "shifts.npz")["s"]; b = lambda Z: np.stack([np.roll(z, -k, 0) for z, k in zip(Z, e)])
def sheet(items, name, w=1000):
    H_ = sum(52 + im.shape[0] + 16 for _, im in items); s = Image.new("RGB", (w + 40, H_ + 10), BG); d = ImageDraw.Draw(s); y = 8
    for t, im in items: d.text((20, y), t, font=F, fill=INK); s.paste(Image.fromarray(im.astype(np.uint8)), (20, y + 46)); y += 52 + im.shape[0] + 16
    s.save(OUT + name)
def tone(m, q=.995, top=None): return np.repeat(np.clip(m / (top or np.quantile(m, q)) * 255, 0, 255)[..., None], 3, 2)
def dens(N, V, s): return G(N, s, mode=("nearest", "wrap")) / np.maximum(G(V, s, mode=("nearest", "wrap")), 2e-3)
V = X.sum(0); L = X[0] + X[1]; big = lambda a: np.repeat(a, 2, 0)
a1, a2 = dens(L, V, (3, 3)), dens(b(L), b(V), (3, 3)); top = np.quantile(a2, .985)
sheet([("Dots averaged, rows as they stand", big(tone(a1, top=top))), ("The same dots, each row put back", big(tone(a2, top=top)))], "put-back.png")
M = np.zeros((249, 1000, 3)) + 40
for k in range(43): M[k] = np.where(np.roll(np.tile(H, 4), s0[k])[700:1700, None] == 1, 255, 0)
gc = np.zeros((249, 1000)); gc[:, GRID] = 1; g1 = G(lit[1:] * gc, (4, 7)) / np.maximum(G(gc, (4, 7)), 1e-3)
D = b(X[0]); S_ = G(D, (4, 6)) / np.maximum(G(b(L), (4, 6)), 2e-3); C = np.zeros((249, 1000, 3)); C += S_[..., None] * np.array([230, 159, 0]) + (1 - S_[..., None]) * np.array([86, 180, 233]); C *= np.clip(a2 / top, .25, 1)[..., None]
sheet([("1. Marks of HARVEST, rows 2 to 44", M), ("2. Streak and dark bands, rows put back", tone(a2, top=top)), ("3. Dim dots orange, bright dots blue", C), ("4. Where the upright grid lines show", tone(g1))], "layers.png")
r = J[0].astype(np.uint8); sheet([(f"Pixels {a+1} to {a+250}", np.repeat(np.repeat(r[a:a + 250][None], 60, 0), 4, 1)) for a in range(0, 1000, 250)], "first-row.png")
