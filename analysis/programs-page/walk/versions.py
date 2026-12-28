"""Draws versions.png: versions of programs and files beside the days on which the videos were posted.
Run from the project folder: nice python3 -B analysis/programs-page/walk/versions.py > analysis/programs-page/walk/versions.txt   (numpy, Pillow, matplotlib's font list)
Upload dates: viewer/timeline/uploads.json (UTC; for the second channel after 21 May 2016 the community's day). Versions, and where each date is written down:
  Blender 2.77a   7 April 2016 (tag in Blender's public repository, page breadth); 2.78 September 2016 and 2.79 September 2017 (page cullet)
  Hearthstone     13 May to 22 July 2015 (analysis/lock-ico/sources.txt)
  libcef.dll      built 12 February 2015 (page brine)
  Qt5WebKit.dll   in Shotcut 15.09, September 2015, and 16.05, May 2016 (page brine)
  Unreal 4.7      February 2015 (pages season-15-files, hull)"""
import json, sys, datetime as D
sys.path.insert(0, "analysis/shorter-pages")
from kit import sheet, words, font, INK, DIM, ORANGE, BG
up = {s["id"]: s for s in json.load(open("viewer/timeline/uploads.json"))}
T = lambda y, m, d=1: D.datetime(y, m, d, tzinfo=D.timezone.utc).timestamp()
A, B, L, R = T(2015, 1), T(2018, 1), 20, 980
X = lambda t: L + (min(max(t, A), B) - A) / (B - A) * (R - L)
BAR, LINE, STEP, TOP = "#6b6b68", "#2c2c2a", 146, 150
rows = ["Blender: the versions that fit the shapes",
  ("Version 2.77a", "April to September 2016", T(2016, 4, 7), T(2016, 9, 30), [("fend", "FEND", "m"), ("breadth", "BREADTH", "m")]),
  ("Version 2.78", "until September 2017", T(2016, 9, 30), T(2017, 9), [("stem", "STEM", "m"), ("cullet", "CULLET", "m")]),
  ("2.77a or 2.78", "cannot be told apart", T(2016, 4, 7), T(2017, 9), [("slim", "SLIM", "r"), ("locus", "LOCUS", "l")]),
  ("2.77a or 2.78", "the same, videos of 2017", T(2016, 4, 7), T(2017, 9), [("point", "POINT", "r"), ("dual", "DUAL", "l")]),
  "Files that are only played as sound",
  ("Hearthstone.exe", "current May to July 2015", T(2015, 5, 13), T(2015, 7, 22), [("lock", "LOCK", "m")]),
  ("Unreal Engine 4.7", "from February 2015", T(2015, 2), B, [("season-15", "season 15", "m"), ("hull", "HULL", "m")]),
  ("libcef.dll", "built February 2015", T(2015, 2, 12), B, [("brine", "BRINE", "m")]),
  ("Shotcut", "15.09 to 16.05", T(2015, 9), T(2016, 5, 31), [("brine", "BRINE", "m")]),
]
H = TOP + sum(70 if isinstance(r, str) else STEP for r in rows)
im, d = sheet(H)
d.rectangle([L, 16, L + 50, 34], fill=BAR); words(d, L + 64, 38, "current, or could be used", DIM, 34)
d.ellipse([L + 580, 13, L + 604, 37], fill=ORANGE); words(d, L + 618, 38, "videos posted", DIM, 34)
for y in (2015, 2016, 2017): x = X(T(y, 1)); d.line([x, 66, x, H], fill=LINE, width=2); words(d, x + 10, 104, str(y), DIM, 36)
y = TOP
for r in rows:
    if isinstance(r, str): d.rectangle([L, y - 12, R, y + 52], fill=BG); words(d, L, y + 36, r, ORANGE, 36); y += 70; continue
    name, note, a, b, marks = r; c = y + 72; w = d.textlength(name, font=font(36))
    d.line([L, y - 10, R, y - 10], fill=LINE, width=1)
    d.rectangle([L, y - 6, L + w + 30 + d.textlength(note, font=font(34)), y + 46], fill=BG)
    words(d, L, y + 34, name, INK, 36); words(d, L + w + 22, y + 34, note, DIM, 34)
    d.rounded_rectangle([X(a), c - 9, X(b), c + 9], 4, fill=BAR)
    for who, label, side in marks:
        p, q = up[who]["first"], up[who]["last"]; x0, x1, k = X(p), X(q), 12; print(name, "|", label, *[D.datetime.fromtimestamp(v, D.timezone.utc).strftime("%d %B %Y") for v in (p, q)], sep="  ")
        d.rounded_rectangle([x0 - k - 2, c - k - 2, x1 + k + 2, c + k + 2], k + 2, fill=BG); d.rounded_rectangle([x0 - k, c - k, x1 + k, c + k], k, fill=ORANGE)
        w = d.textlength(label, font=font(34)); tx = {"l": x0 - k, "m": (x0 + x1 - w) / 2, "r": x1 + k - w}[side]
        d.rectangle([tx - 6, c + 18, tx + w + 6, c + 58], fill=BG); words(d, tx, c + 48, label, INK, 34)
    y += STEP
im.save("analysis/programs-page/walk/versions.png", optimize=True); print(im.size)
