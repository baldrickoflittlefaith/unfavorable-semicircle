"""The nine steps of BREADTH: a drawing (steps.png), a model for the 3D viewer (breadth-nine-steps.model.json), and two figures made from pictures of analysis/breadth-mixed and breadth-hidden.
nice PYTHON -B analysis/breadth-page/draw.py STEPS.npz      from the project folder; STEPS.npz comes from run.sh. Then viewer/clouds.py and wiki/build.py"""
import sys, numpy as np; sys.path[:0] = ["tools"]
from model import points, lines, save
from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager
O = "analysis/breadth-page/"; U = 20.99; BG = "#0c0c0c"; INK = "#f3f3f1"; DIM = "#a5a5a2"; ONE = np.array([240, 150, 60.]); TWO = np.array([90, 170, 255.]); rng = np.random.default_rng(0)
font = lambda n: ImageFont.truetype(font_manager.findfont("Noto Sans"), n)
z = np.load(sys.argv[1]); V = {k: z["v%d" % k] * U for k in range(1, 10)}; E = {k: z["e%d" % k] for k in range(1, 10)}
# which corners belong to the second layer of Solidify: by number up to step 5; afterwards by following each corner back through the deletions
L = {1: np.zeros(386, bool), 2: np.zeros(177, bool)}
for k in (3, 4, 5): L[k] = np.arange(len(V[k])) % 354 >= 177
def follow(small, big, layer):      # small is big with corners left out, order kept
    out = np.empty(len(small), bool); j = 0
    for i, p in enumerate(small):
        while np.abs(big[j] - p).max() > 1e-4: j += 1
        out[i] = layer[j]; j += 1
    return out
L[6] = follow(V[6], V[5], L[5]); L[7] = L[6]; L[8] = follow(V[8], V[7], L[7]); L[9] = np.tile(L[8], 16)
NAMES = ["Rounded cube", "Half deleted", "Second layer", "Turned about Z", "Turned about Y", "Half deleted", "Half moved in", "Regions deleted", "Turned about Z"]
moved = np.abs(V[7] - V[6]).max(1) > 1e-3; print("step 7 moves", moved.sum(), "of", len(moved)); print("distances of step 8:", np.percentile(np.linalg.norm(V[8], axis=1), [0, 5, 50, 95, 100]).round(1))

def rot(y, p): cy, sy, cp, sp = np.cos(y), np.sin(y), np.cos(p), np.sin(p); return np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]])
def steps():
    W, H = 1000, 1290; S = 2; im = Image.new("RGB", (W * S, H * S), BG); d = ImageDraw.Draw(im); half = 145 * S
    for k in range(1, 10):
        cx, cy = ((k - 1) % 3 * 333 + 167) * S, ((k - 1) // 3 * 430 + 262) * S; near = k < 3; R = np.eye(3) if 5 <= k <= 8 else rot(.5, -1.1); scale = half / (20 if near else 90)
        P = V[k] @ R.T; depth = ((P[:, 2] / (19 if near else 87)) + 1) / 2; xy = np.stack([cx + P[:, 0] * scale, cy - P[:, 1] * scale], 1); col = np.where(L[k][:, None], TWO, ONE) * (.3 + .7 * depth[:, None].clip(0, 1))
        if k == 9: col = (V[9] + [111, 107, 109]).clip(0, 255) * .8 + 51
        if k <= 3:
            for i, j in E[k][np.argsort(depth[E[k]].mean(1))]: d.line([*xy[i], *xy[j]], fill=tuple(col[[i, j]].mean(0).astype(int)), width=2 * S if near else S)
        r = {1: 3, 2: 4, 3: 3, 4: 1.3}.get(k, .55) * S; w = np.argsort(depth)
        if len(w) > 50000: w = w[np.sort(rng.permutation(len(w))[:50000])]
        for i in w: d.ellipse([xy[i, 0] - r, xy[i, 1] - r, xy[i, 0] + r, xy[i, 1] + r], fill=tuple(col[i].astype(int)))
        if k == 8:
            for a, b, c, e in ((-1.65, 8.59, -10.36, 88), (-88, 88, 2.67, 4.98), (38.27, 47.69, -78, 78)): d.rectangle([cx + a * scale, cy - e * scale, cx + b * scale, cy - c * scale], outline=INK, width=S)
        d.text((cx, cy - half - 78 * S), "%d  %s" % (k, NAMES[k - 1]), font=font(34 * S), fill=INK, anchor="mm"); d.text((cx, cy - half - 36 * S), "{:,} corners".format(len(P)), font=font(30 * S), fill=DIM, anchor="mm")
    im.resize((W, H), Image.LANCZOS).save(O + "steps.png", optimize=True)

def model():
    parts = []; mid = lambda P: P * 1.4 + 127.5; n = {4: 5664, 5: 7000, 6: 7000, 7: 7000, 8: 7000, 9: 10000}
    light = lambda P, c: c * (.45 + .55 * ((P @ np.array([-.45, .65, .6]) / np.linalg.norm(P, axis=1).clip(1)) * .5 + .5))[:, None]
    for k in range(1, 10):
        name = "%d %s" % (k, NAMES[k - 1])
        if k <= 3: parts.append(lines(name + ", edges", mid(V[k][E[k]].reshape(-1, 3)), ("#777777", "#f0963c", "#f0963c")[k - 1], hidden=k > 2))
        if k in (2, 3): parts.append(points(name + ", corners", mid(V[k]), tints=np.where(L[k][:, None], TWO, ONE), size=3, hidden=k > 2))
        if k > 3:
            w = np.sort(rng.permutation(len(V[k]))[:n[k]]); P = V[k][w]; parts.append(points(name, mid(P), tints=(P + [111, 107, 109]).clip(0, 255) * .8 + 51 if k == 9 else light(P, np.where(L[k][w][:, None], TWO, ONE)), size=1.7, hidden=True))
    save(O + "breadth-nine-steps.model.json", "BREADTH, step by step", parts, box=False)

def hues():
    a = Image.open("analysis/breadth-mixed/breadth-hues.png").convert("RGB"); im = Image.new("RGB", (1000, 580), BG); d = ImageDraw.Draw(im)
    for i, (x, t) in enumerate(((405, "Calculated"), (1158, "As sent"))): im.paste(a.crop((x - 270, 150, x + 270, 680)).resize((490, 481), Image.LANCZOS), (5 + 500 * i, 90)); d.text((250 + 500 * i, 45), t, font=font(40), fill=INK, anchor="mm")
    im.save(O + "hues.png", optimize=True)
    im = Image.new("RGB", (1000, 760), BG); d = ImageDraw.Draw(im)
    for i, w in enumerate((1376, 1300)): b = Image.open("analysis/breadth-hidden/first-look-%d.png" % w).convert("RGB"); h = 293088 // w * 2; im.paste(b.crop((0, 0, w, h)).resize((1000, 310), Image.LANCZOS), (0, 60 + 380 * i)); d.text((10, 30 + 380 * i), "{:,} corners in a row".format(w), font=font(36), fill=INK, anchor="lm")
    im.save(O + "widths.png", optimize=True)

def panels(source, boxes, titles, name, high):
    a = Image.open(source).convert("RGB"); im = Image.new("RGB", (1000, high + 90), BG); d = ImageDraw.Draw(im)
    for i, (b, t) in enumerate(zip(boxes, titles)): im.paste(a.crop(b).resize((490, high), Image.LANCZOS), (5 + 500 * i, 85)); d.text((250 + 500 * i, 42), t, font=font(38), fill=INK, anchor="mm")
    im.save(O + name, optimize=True)
steps(); model(); hues()
panels("analysis/breadth-steps/breadth-steps.png", ((696, 69, 1285, 658), (1374, 69, 1961, 658)), ("Inner part", "Whole"), "regions.png", 490)
panels("analysis/breadth-point/breadth-turned-edges.png", ((5, 150, 465, 410), (465, 150, 930, 410)), ("Calculated ring", "Ring in the video"), "ring.png", 277)
