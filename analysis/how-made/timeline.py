"""Draws analysis/how-made/timeline.png: when each identified file or program version existed, against the dates of the videos.
Run from the project folder: python3 -B analysis/how-made/timeline.py   (needs numpy, Pillow and matplotlib's font list)
Upload dates are read from viewer/timeline/uploads.json (UTC). Dates of files and versions, and where each is written down:
  DOOM3.exe 1.3.1       built 16 January 2007         analysis/lock-icons/sources.txt
  Hearthstone.exe       13 May to 22 July 2015        analysis/lock-ico/sources.txt (dates of builds 8834 and 9554 on the update server)
  Unreal Engine 4.7     February 2015                 wiki page season-15-files. No end is drawn, because an old version can still be used
  Blender 2.78, 2.79    September 2016 and 2017       wiki page cullet
  Blender 2.77a         7 April 2016                  date of the tag v2.77a in Blender's public repository
  LEE                   14 March 2016                 wiki page lee, since its first tweets are not saved
  end of the second app 6 June 2016                   wiki page twitter (NIL 30661)"""
import json, sys, datetime as D
sys.path.insert(0, "analysis/shorter-pages")
from kit import sheet, words, font, INK, DIM, ORANGE, BG
up = {s["id"]: s for s in json.load(open("viewer/timeline/uploads.json"))}
T = lambda y, m, d=1: D.datetime(y, m, d, tzinfo=D.timezone.utc).timestamp()
A, B, L, R = T(2015, 1), T(2018, 1), 20, 980
X = lambda t: L + (min(max(t, A), B) - A) / (B - A) * (R - L)
OPEN = T(2016, 6)      # where the bar of a version without a known date begins to fade
BAR, LINE, STEP, TOP = "#666663", "#2c2c2a", 146, 150
rows = [  # title, note, bar from, bar to, videos as (id or two times, label, which part of the label stands under the mark: left, middle or right end)
  ("DOOM3.exe 1.3.1", "built January 2007", A, B, [("lock", "LOCK", "m")]),
  ("Hearthstone.exe", "current May 13 to July 22, 2015", T(2015, 5, 13), T(2015, 7, 22), [("lock", "LOCK", "m")]),
  ("Unreal Engine 4.7", "from February 2015", T(2015, 2), B, [("season-15", "season 15", "m")]),
  ("Blender 2.77a", "April to September 2016", T(2016, 4, 7), T(2016, 9), [("breadth", "BREADTH", "m")]),
  ("Blender 2.78", "until 2.79 in September 2017", T(2016, 9), T(2017, 9), [("stem", "STEM", "m"), ("cullet", "CULLET", "m")]),
  ("Order of Remesh", "a tool of Blender; 2016", None, None, [("fend", "FEND", "m"), ("slim", "SLIM", "r"), ("locus", "LOCUS", "l")]),
  ("Order of Remesh", "2017", None, None, [("point", "POINT", "r"), ("dual", "DUAL", "l")]),
  ("Audacity", "version not known", None, None, [("locus", "LOCUS", "m")]),
  ("Files as sound", "opened as raw sound", None, None, [("season-15", "season 15", "m"), ("brine", "BRINE", "m"), ("harvest", "HARVEST", "m")]),
  ("Text as sound", "100 values a second", None, None, [("quot", "QUOT", "m"), ("fend", "FEND, FOND, MAX TEND", "l"), ("fond", "", "m"), ("max-tend", "", "m")]),
  ("Text as sound", "300 values a second", None, None, [("clean", "CLEAN", "m"), ("cullet", "CULLET", "m")]),
  ("Posting apps on Twitter", "three in turn", None, None, [((up["el"]["first"], up["el"]["last"]), "", "l"), ((T(2016, 3, 14), T(2016, 6, 6)), "", "l"), ((up["nil"]["last"], up["depth"]["last"]), "", "r")]),
]
H = TOP + STEP * len(rows) - 6
im, d = sheet(H)
d.rectangle([L, 16, L + 50, 34], fill=BAR); words(d, L + 64, 38, "version current or available", DIM, 34)
d.ellipse([L + 580, 13, L + 604, 37], fill=ORANGE); words(d, L + 618, 38, "videos posted", DIM, 34)
for y in (2015, 2016, 2017):
    x = X(T(y, 1)); d.line([x, 66, x, H], fill=LINE, width=2); words(d, x + 10, 104, str(y), DIM, 36)
for i, (name, note, a, b, marks) in enumerate(rows):
    y = TOP + STEP * i; c = y + 72; w = d.textlength(name, font=font(36))
    d.line([L, y - 10, R, y - 10], fill=LINE, width=1)
    d.rectangle([L, y - 6, L + w + 30 + d.textlength(note, font=font(34)), y + 46], fill=BG)
    words(d, L, y + 34, name, INK, 36); words(d, L + w + 22, y + 34, note, DIM, 34)
    if a == OPEN:
        for q in range(12): x0, x1 = (X(a) + (X(b) - X(a)) * v / 12 for v in (q, q + 1)); d.rectangle([x0, c - 9, x1, c + 9], fill=tuple(int(12 + (v - 12) * (q + 1) / 12) for v in (102, 102, 99)))
    elif a is not None: d.rounded_rectangle([X(a), c - 9, X(b), c + 9], 4, fill=BAR)
    for who, label, side in marks:
        span = isinstance(who, tuple); p, q = who if span else (up[who]["first"], up[who]["last"]); x0, x1, r = X(p), X(q), 12
        if span: d.rectangle([x0, c - 9, max(x1 - 2, x0 + 4), c + 9], fill=ORANGE)
        else:
            d.rounded_rectangle([x0 - r - 2, c - r - 2, x1 + r + 2, c + r + 2], r + 2, fill=BG); d.rounded_rectangle([x0 - r, c - r, x1 + r, c + r], r, fill=ORANGE)
        if label:
            w = d.textlength(label, font=font(34)); tx = {"l": x0 - r, "m": (x0 + x1 - w) / 2, "r": x1 + r - w}[side]
            d.rectangle([tx - 6, c + 18, tx + w + 6, c + 58], fill=BG); words(d, tx, c + 48, label, INK, 34)
im.save("analysis/how-made/timeline.png", optimize=True); print(im.size)
