"""versions.png: the day on which each shape was posted, beside the time for which each version of Blender was the newest.  thumb-harvest.png: the dark bands of HARVEST for the table of shapes.
From the project folder: nice PYTHON -B analysis/3d-page/v2/versions.py > analysis/3d-page/v2/versions.txt   (numpy, Pillow, matplotlib)
Posting days: viewer/timeline/uploads.json. Blender 2.77a: 7 April 2016; 2.78: September 2016; 2.79: September 2017 (pages breadth and cullet). Only the month is known for the last two; the bars change at the end of September 2016 and at the start of September 2017."""
import base64, datetime as DT, json, sys; sys.path[:0] = ["analysis/shorter-pages"]
import matplotlib
from kit import *
D = "analysis/3d-page/v2/"; up = {s["id"]: s for s in json.load(open("viewer/timeline/uploads.json"))}
T = lambda y, m, d=1: DT.datetime(y, m, d, tzinfo=DT.timezone.utc).timestamp(); A, B, L, R = T(2016, 4), T(2017, 10), 440, 990; X = lambda t: L + (t - A) / (B - A) * (R - L)
rows = [("fend", "FEND", "2.77a"), ("harvest", "HARVEST", "2.77a, 2.78"), ("slim", "SLIM", "2.77a, 2.78"), ("fond", "FOND", "2.77a"), ("locus", "LOCUS", "2.77a, 2.78"), ("breadth", "BREADTH", "2.77a likely"), ("stem", "STEM", "2.78 likely"), ("point", "POINT", "2.77a, 2.78"), ("moth", "MOTH", "2.78"), ("dual", "DUAL", "2.77a, 2.78"), ("cullet", "CULLET", "2.78 likely")]
rows.sort(key=lambda r: up[r[0]]["first"]); S, TOP = 62, 150; H = TOP + S * len(rows) + 10; im, d = sheet(H)
words(d, 0, 90, "Work", DIM, 34); words(d, 200, 90, "Fits", DIM, 34)
for a, b, t, c in ((T(2016, 4, 7), T(2016, 9, 30), "2.77a", "#26364a"), (T(2016, 9, 30), T(2017, 9), "2.78", "#3a2c22")): d.rectangle([X(a), 108, X(b) - 3, H - 10], fill=c); words(d, (X(a) + X(b)) / 2, 68, t, INK, 36, "mm")
words(d, L, 30, "The newest version was", DIM, 34)
for i, (k, n, v) in enumerate(rows):
    y = TOP + S * i; p, q = up[k]["first"], up[k]["last"]; words(d, 0, y + 12, n, INK, 36); words(d, 200, y + 12, v, DIM, 34); d.line([L, y, R, y], fill="#5a5a57", width=1); d.rounded_rectangle([X(p) - 11, y - 11, X(q) + 11, y + 11], 11, fill=ORANGE)
    print(n, v, *[DT.datetime.fromtimestamp(t, DT.timezone.utc).strftime("%d %B %Y") for t in (p, q)], sep=" | ")
im.save(D + "versions.png", optimize=True); print(im.size)
m = json.load(open("analysis/harvest-bands/harvest-bands.model.json")); print(m["title"], [(p["name"], p.get("hidden")) for p in m["parts"]])
P = [np.frombuffer(base64.b64decode(p["points"]), "<u2").reshape(-1, 3) / 257 for p in m["parts"] if "points" in p]; print([len(p) for p in P])
Q = np.concatenate(P); y, t = -.62, .42; cy, sy, cp, sp = np.cos(y), np.sin(y), np.cos(t), np.sin(t); V = np.array([[cy, 0, sy], [sp * sy, cp, -sp * cy], [-cp * sy, sp, cp * cy]]); q = Q @ V.T; q -= (q.max(0) + q.min(0)) / 2; r = np.abs(q[:, :2]).max() * 1.06
ink = np.array(matplotlib.colormaps["plasma"](.12 + .85 * np.arange(len(Q)) / len(Q)))[:, :3] * 255; t = Image.new("RGB", (300, 300), BG); e = ImageDraw.Draw(t)
for i in np.argsort(q[:, 2]): x, w = 150 + q[i, 0] / r * 150, 150 - q[i, 1] / r * 150; e.ellipse([x - 1.6, w - 1.6, x + 1.6, w + 1.6], fill=tuple(int(c) for c in ink[i]))
t.quantize(64, dither=0).save(D + "thumb-harvest.png", optimize=True)
