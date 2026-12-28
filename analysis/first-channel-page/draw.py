"""The whole first channel as videos per day, with its single videos: days.png. From the project folder:
nice python3 -B analysis/first-channel-page/draw.py
The counts are those of measure.py, in UTC. A day with only a few videos is drawn 6 pixels high so that it can be seen."""
import datetime as D, sys; sys.path[:0] = ["analysis/first-channel-page", "analysis/shorter-pages"]
from measure import days
from kit import sheet, font, BG, INK, DIM
def words(d, x, y, t, c=INK, n=36, a="ls"): d.text((x, y), t, font=font(n), fill=c, anchor=a, stroke_width=6, stroke_fill=BG)
BLUE, ORANGE, LOST = "#338ced", "#e76624", "#8f4420"; day = D.date.fromisoformat; H = 1130
im, d = sheet(H); X0, PX, TOP = 14, 5.35, 8000
words(d, 14, 48, "Videos posted per day", n=42)
for x, y, c, t in ((14, 78, BLUE, "original series"), (340, 78, ORANGE, "BRILL, saved"), (640, 78, LOST, "BRILL, lost")): d.rectangle([x, y + 4, x + 26, y + 30], fill=c); words(d, x + 38, y + 30, t, n=34)
def panel(a, b, base, high, singles, labels, lines=((4000, 986, "rs"), (8000, 986, "rs"))):
    a, b = day(a), day(b); x = lambda q: X0 + (q - a).days * PX; h = lambda n: n / TOP * high
    for n, lx, side in lines: d.line([X0, base - h(n), 986, base - h(n)], fill="#2c2c30", width=2); words(d, lx, base - h(n) - 8, f"{n:,}", DIM, 34, side)
    m = a
    while m <= b: d.line([x(m), base, x(m), base + 12], fill=DIM, width=2); words(d, x(m) + 6, base + 42, m.strftime("%b") + (" " + str(m.year) if m == a or m.month == 1 else ""), DIM, 34); m = (m.replace(day=1) + D.timedelta(32)).replace(day=1)
    d.line([X0, base, 986, base], fill=DIM, width=2)
    for q in sorted(days):
        if not a <= q <= b: continue
        o = sum(c[0] for i, c in days[q].items() if i.startswith("season")); r, s = days[q].get("brill", [0, 0]); y = base
        for n, c in ((o, BLUE), (s, ORANGE), (r - s, LOST)):
            if n: k = max(h(n), 6); d.rectangle([x(q), y - k, x(q) + 4, y - 1], fill=c); y -= k
    for q, t, row, side in singles:
        q = day(q); y = base + 72 + row * 42; cx = x(q) + 2; d.line([cx, base + 2, cx, y], fill=INK, width=2); d.ellipse([cx - 7, y - 7, cx + 7, y + 7], fill=INK); words(d, cx + (14 if side == "l" else -14), y + 12, t, n=34, a=side + "s")
    for q, n, t, side in labels: words(d, x(day(q)), base - h(n) - 12, t, n=34, a=side + "s")
panel("2015-04-01", "2015-09-22", 580, 390, [("2015-07-18", "LOCK", 0, "l"), ("2015-08-10", "OR (4)", 1, "l")], [("2015-04-05", 4500, "seasons 1–8", "l"), ("2015-05-26", 3100, "9, 10", "l"), ("2015-06-11", 900, "11–14", "l"), ("2015-08-07", 6700, "15–18", "r")])
panel("2015-09-01", "2016-02-29", 950, 390, [("2015-12-28", "DELOCK", 0, "r"), ("2016-01-05", "nameless", 1, "r"), ("2016-02-02", "PER", 0, "r"), ("2016-02-14", "BRILL B", 1, "r"), ("2016-02-21", "QUOT", 2, "r")], [("2015-12-31", 300, "19–22", "r"), ("2016-01-04", 300, "23", "l"), ("2016-02-07", 300, "24, 25", "r"), ("2016-02-13", 3000, "BRILL", "r")], ((4000, 14, "ls"),))
im.save("analysis/first-channel-page/days.png", optimize=True); print(im.size)
