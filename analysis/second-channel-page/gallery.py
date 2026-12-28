"""The gallery on the wiki page "The second channel": 25 entries in the order posted, each with its real picture. Run from the project folder, after table.py:
nice python3 -B analysis/second-channel-page/gallery.py
Makes gallery.png. Which entries: every one that table.py calls solved or partly solved (31), less six that would show the same again or nothing:
three other parts of the BRILL picture, the ten numbered videos (copies of BRINE), RESQEN (like SQEN) and MAX TEND (plain brown).
3D shapes are drawn from the colours of the frames: red across, green up, blue as depth, each dot in its own colour, made lighter. The angle of view is chosen by this project."""
import io, re, subprocess, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
O, V, G, DOCS = "analysis/second-channel-page/", "viewer/composites/", "analysis/pictures-study/gallery/", "sources/community-wiki/docs/"
BG, INK, FLAT, SHAPE, SMALL = "#0c0c0c", "#f3f3f1", "#338ced", "#e76624", "#a5a5a2"; W, N = 1000, 5; CELL = W // N; P = 186
rgb = lambda k: np.fromfile(f"{V}{k}.rgb", "u1").reshape(-1, 3)
raw = lambda k, w: rgb(k)[: len(rgb(k)) // w * w].reshape(-1, w, 3)
opened = lambda f, box=None: np.array((lambda i: i.crop(box) if box else i)(Image.open(f).convert("RGB")))
def fit(a, light=1):
    """A picture at the size of the cell, its shape kept."""
    a = np.clip(np.asarray(a, float) * light, 0, 255).astype("u1"); h, w = a.shape[:2]; k = P / max(h, w); im = Image.fromarray(a).resize((round(w * k), max(1, round(h * k))), Image.BOX if k < 1 else Image.NEAREST)
    c = Image.new("RGB", (P, P), "#000"); c.paste(im, ((P - im.width) // 2, (P - im.height) // 2)); return c
def frame(path, t):
    out = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", path, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True, check=True).stdout
    return np.array(Image.open(io.BytesIO(out)).convert("RGB"))
def shape(p, turn, tilt, zoom=1, dot=2):
    """Points seen from one side; the nearest are drawn last."""
    q = np.asarray(p, float); c = (np.percentile(q, 4, 0) + np.percentile(q, 96, 0)) / 2; x, y, z = (q - c).T
    x, z = x * np.cos(turn) + z * np.sin(turn), z * np.cos(turn) - x * np.sin(turn); y, z = y * np.cos(tilt) - z * np.sin(tilt), z * np.cos(tilt) + y * np.sin(tilt)
    big = P * 2; r = max(np.percentile(abs(x), 97), np.percentile(abs(y), 97)) * 1.15 / zoom; u, v = (big / 2 + x / r * big / 2).astype(int), (big / 2 - y / r * big / 2).astype(int)
    ok = (u >= 0) & (v >= 0) & (u < big - dot) & (v < big - dot); order = np.argsort(z[ok])[::-1]; depth = (z[ok] - z[ok].min()) / np.ptp(z[ok]); col = (90 + q[ok] * .65) * (1.05 - .6 * depth)[:, None]
    img = np.zeros((big, big, 3)); u, v = u[ok][order], v[ok][order]
    for dx in range(dot):
        for dy in range(dot): img[v + dy, u + dx] = col[order]
    return fit(img)
S = lambda k, n: np.concatenate([rgb(f"series/{k}-{i}") for i in range(n)])
file = lambda s: str(next(p for p in sorted(Path("one-offs/second-channel").iterdir()) if re.match(rf"♐?{s}[-.]", p.name)))
harvest = np.delete(raw("one-offs/harvest", 750), np.arange(8, 750, 15), 1)
CELLS = [("RELOCK", FLAT, lambda: fit(opened(G + "lock-relock-250x250.png", (500, 0, 1000, 500)))), ("REDLOC", SMALL, lambda: fit(opened(DOCS + "REDLOC_composite.png"))),
    ("RETIO", SMALL, lambda: fit(frame(file("RETIO"), 60))), ("SQEN", SMALL, lambda: fit(frame(file("SQEN"), 20))),
    ("BRINE", FLAT, lambda: fit(np.array(Image.fromarray(opened(DOCS + "BRINE_composite.png")).resize((1000, 160))))), ("FEND", SHAPE, lambda: fit(opened(G + "fend-third-section-99x99.png", (0, 0, 495, 495)))),
    ("FOND", FLAT, lambda: fit(opened(G + "fond-200x228.png", (0, 0, 800, 912)))), ("JALVINSACH", FLAT, lambda: fit(raw("one-offs/jalvinsach", 500), 6)), ("RECOVER", SMALL, lambda: fit(frame(file("RECOVER"), 3))),
    ("BROTHER", FLAT, lambda: fit(opened(G + "brother-512x512.png"), 1.5)), ("HARVEST", FLAT, lambda: fit(harvest, 1.4)), ("RAPID", FLAT, lambda: fit(opened(G + "rapid-500.png"))), ("LOCUS", SHAPE, lambda: shape(S("locus", 2), 1.2, .3)),
    ("CRIMP", SMALL, lambda: fit(opened(DOCS + "crimp.n25.png"))), ("CLEAN", FLAT, lambda: fit(opened(G + "clean-512x512.png"))), ("BREADTH", SHAPE, lambda: shape(S("breadth", 2), .5, .35)), ("STEM", SHAPE, lambda: shape(rgb("one-offs/stem")[:294192], 2.2, .3, 1.1, 4)),
    ("UPRIGHT", SMALL, lambda: fit(frame(file("UPRIGHT"), 2))), ("DIAGONAL", SHAPE, lambda: shape(rgb("one-offs/diagonal"), .6, .3)), ("MOTH", SMALL, lambda: fit(opened("analysis/ramps/moth-chart-and-residuals.png", (0, 0, 495, 495)))),
    ("GOLDEN", FLAT, lambda: fit(raw("one-offs/golden", 769), 1.6)), ("DUAL", SHAPE, lambda: shape(S("dual", 10), .5, .35)), ("HULL", SHAPE, lambda: fit(frame(file("HULL"), 17))), ("BROAD", FLAT, lambda: fit(S("broad", 10)[:1000000].reshape(1000, 1000, 3), 4)),
    ("BRING", SMALL, lambda: fit(opened("analysis/second-pages/bring-sizes.png", (608, 62, 1160, 614))))]
when = {}   # first day, from counts.txt
for l in open(O + "counts.txt", encoding="utf-8"):
    m = re.match(r"   (\d{4}-\d\d-\d\d) \S+ \d+ (.+?) \|", l)
    if m: when[m[2]] = m[1]
assert [n for n, *_ in CELLS] == sorted((n for n, *_ in CELLS), key=lambda n: (when[n], list(when).index(n))), "not in the order posted"
name = ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf", 34)
H = P + 100; rows = -(-len(CELLS) // N); im = Image.new("RGB", (W, rows * H), BG); d = ImageDraw.Draw(im); M = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
for i, (n, c, make) in enumerate(CELLS):
    x, y = i % N * CELL + 7, i // N * H; im.paste(make(), (x, y + 4)); d.rectangle((x, y + P + 6, x + P - 1, y + P + 11), fill=c)
    y1, m1, d1 = when[n].split("-"); d.text((x, y + P + 9), n, font=name, fill=INK); d.text((x, y + P + 46), f"{M[int(m1) - 1]} {int(d1)}, ’{y1[2:]}", font=name, fill=SMALL)
    assert d.textlength(n, font=name) <= CELL - 6, (n, d.textlength(n, font=name))
im.save(O + "gallery.png", optimize=True); print(len(CELLS), im.size)
