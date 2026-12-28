"""Draws every account by date (accounts.png). Run from the project folder:
nice python3 -B analysis/diagrams-words/accounts.py
Dates: wiki/pages/start/timeline.md, channels.md, twitter/twitter.md (when accounts were made), creator/google-plus.md, disputed/ot-channel.md and third-channel.md.
The first channel's days with uploads come from analysis/videos.csv (without 10 June 2015, a wrong date that analysis/README.md explains)."""
import csv, datetime, sys; sys.path.insert(0, "analysis/diagrams-words")
from style import *
days = sorted({datetime.datetime.fromtimestamp(float(r["time_utc_epoch"]), datetime.timezone.utc).date() for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["time_utc_epoch"]})
first = [(d.isoformat(), d.isoformat()) for d in days if d.isoformat() != "2015-06-10"]; print("first channel: days with uploads", len(first), first[0][0], first[-1][0])
one = lambda *d: [(x, x) for x in d]
NOW, W = "2026-12-26", 952 / 12   # the end of the drawing, and the pixels for each of its twelve years
A = [("First YouTube channel", "Suspended by YouTube", "2015-03-30", "2016-02-25", first + one("2015-07-18", "2015-08-10", "2015-12-28", "2016-01-05", "2016-02-02", "2016-02-21") + [("2016-02-14", "2016-02-25")], 0, 1),
     ("Google+ page", "Four posts. Google+ closed in 2019", "2016-02-19", "2019-04-02", one("2016-03-14", "2016-03-15", "2016-09-22", "2019-03-28"), 0, 1),
     ("Second YouTube channel", "Deleted by its owner", "2016-02-25", "2017-09-15", one("2016-02-26", "2016-03-09", "2016-03-18", "2016-05-03", "2016-05-12", "2016-05-24", "2016-10-10", "2016-11-11", "2016-11-25", "2017-01-06", "2017-03-18", "2017-03-29", "2017-05-12", "2017-06-02", "2017-06-24", "2017-09-15", "2016-12-04", "2016-12-07")
      + [("2016-03-25", "2016-03-29"), ("2016-05-16", "2016-05-21"), ("2016-05-26", "2016-06-04"), ("2016-06-11", "2016-06-14"), ("2016-07-12", "2016-07-14"), ("2016-09-23", "2016-10-05"), ("2016-10-10", "2016-10-13"), ("2016-11-14", "2016-11-30"), ("2016-12-05", "2016-12-06"), ("2017-01-28", "2017-03-04"), ("2017-03-19", "2017-03-24"), ("2017-03-30", "2017-04-04")], 0, 1),
     ("First Twitter account", "Deleted the same day", "2016-03-08", "2017-09-15", [("2016-03-08", "2016-05-14"), ("2016-06-16", "2016-07-14"), ("2016-11-14", "2016-11-22"), ("2017-01-29", "2017-02-13")], 0, 1),
     ("Stabilitory Newing, YouTube", "Deleted the same day", "2016-08-24", "2017-09-15", [("2016-09-03", "2016-10-09"), ("2017-05-17", "2017-06-01")], 0, 1),
     ("OT channel, YouTube", "End not known", "2016-02-25", "2017-11-21", one("2016-02-25", "2016-12-24", "2017-06-19"), 0, 0),
     ("Second Twitter account", "Disputed. Gone by April 2019", "2017-11-25", "2019-04-24", one("2017-11-25") + [("2017-12-06", "2017-12-13"), ("2017-12-23", "2017-12-31")], 1, 0),
     ("Third YouTube channel", "Disputed. Still online in 2026", "2017-12-10", NOW, one("2017-12-31", "2018-01-05", "2018-01-22", "2018-01-26", "2018-03-26", "2018-03-29", "2018-04-29", "2018-05-26", "2018-08-17", "2018-10-14", "2018-12-31") + [("2018-05-03", "2018-05-07"), ("2019-12-31", "2020-01-05")], 1, 2),
     ("The 2022 account, Twitter", "On the list. Later state not known", "2019-03-27", "2022-06-09", [("2022-06-01", "2022-06-09")], 0, 3)]
KEY = [("2015-04-05", "First video, April 5, 2015"), ("2016-02-25", "First channel banned, February 25, 2016"), ("2017-09-15", "Accounts deleted, September 15, 2017"), ("2019-03-28", "List of accounts, March 28, 2019"), ("2022-06-09", "The answers, June 9, 2022")]
X = lambda d: 24 + (year(d) - 2015) * W; top, step = 246, 122; H = top + step * len(A) + 175
f, a = canvas(H / 100)
for y in range(2015, 2028):
    x = 24 + (y - 2015) * W; a.plot([x, x], [H - 164, H - 152], color=DIM, lw=2)
    if y < 2027: a.text(x + W / 2, H - 132, str(y), ha="center", va="center", fontsize=21, color=DIM)
a.plot([24, 976], [H - 158] * 2, color=DIM, lw=2)
for i, (d, t) in enumerate(KEY):
    y = 30 + i * 37; a.plot([X(d)] * 2, [y - 14, H - 158], color="#6b6b70", lw=2, ls=(0, (4, 3)), zorder=1); 
    a.text(X(d) + 10, y, t, fontsize=22, va="center", ha="left")
for i, (name, note, s, e, posts, disputed, end) in enumerate(A):
    y = top + i * step; c = ORANGE if disputed else BLUE; yy = y + 37; x = X(s) + 6
    for t, dy, size, k, z in ((name, 0, 25, INK, 5), (note, 71, 22, DIM, 6)): a.text(x, y + dy, t, fontsize=size, va="center", color=k, zorder=z, bbox=dict(fc=BG, ec="none", pad=0))
    a.plot([X(s), X(e)], [yy, yy], color=c, lw=4, alpha=.75, zorder=3, ls="-" if name[:2] != "OT" else (0, (2, 1.2)))
    for p, q in posts: a.add_patch(plt.Rectangle((X(p) - 2.5, yy - 13), X(q) - X(p) + 5, 26, fc=c, ec="none", zorder=4))
    if end == 1: a.plot([X(e)], [yy], marker="X", ms=17, color=INK, mec=BG, mew=1.5, zorder=6)
    if end == 2: a.annotate("", (994, yy), (966, yy), arrowprops=dict(arrowstyle="-|>", color=c, lw=4, mutation_scale=28))
y = H - 74
for x, c, t in ((24, BLUE, "Real, by the 2019 list"), (400, ORANGE, "Disputed")): box(a, x, y - 14, 34, 28, c); a.text(x + 46, y, t, va="center", fontsize=23)
a.plot([610], [y], marker="X", ms=17, color=INK); a.text(630, y, "Closed", va="center", fontsize=23)
a.text(24, H - 28, "Thin line: the account existed. Thick: it was posting", fontsize=22, color=DIM, va="center")
save(f, "accounts.png")
