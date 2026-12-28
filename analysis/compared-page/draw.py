#!/usr/bin/env python3
"""draw.py: methods.png, every row of series.csv that has a given property, at the date it was first posted.
Run with a Python that has matplotlib: python -B analysis/compared-page/draw.py"""
import csv, datetime as D, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as M
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(H, "series.csv"), encoding="utf-8")))
has = lambda k: lambda r: k in r["sound"].split("; ")
short = lambda r: int(r["videos_n"]) >= 3 and r["length_s"] and float(r["length_s"].split(" to ")[0]) < 7 and r["frame"] == "one colour"
ROWS = [("Every row of the table", lambda r: True), None,
        ("Series of clips under 7 seconds", short), ("Longer videos, one color a frame", lambda r: r["frame"] == "one colour" and not short(r)), ("Frame with a pattern of its own", lambda r: r["frame"] == "pattern"), None,
        ("Source: a picture", lambda r: r["source"] == "picture"), ("Source: points or faces in space", lambda r: r["source"] in ("3D points", "3D faces")), ("Source: text (whole video)", lambda r: r["source"] == "text"), None,
        ("Dots: one, black", lambda r: r["dots"] == "one, black"), ("Dots: about ten, mixed shades", lambda r: r["dots"].startswith("about ten")), ("Dots: up to five, light", lambda r: r["dots"].startswith("up to five")), ("Dots: none seen", lambda r: r["dots"].startswith("none")), None,
        ("Sound: the usual voice", has("voice")), ("Sound: the handshake", has("handshake")), ("Sound: text", has("text")), None,
        ("Made at 25, saved at 30", lambda r: r["made_fps"] == "25" and r["saved_fps"] == "30")]
INK, DIM, LINE, BG = "#f3f3f1", "#a5a5a2", "#343437", "#0c0c0c"
KIND = {"accepted": ("#338ced", "o", "Accepted accounts"), "OT": ("#00a888", "D", "OT channel"), "disputed": ("#e76624", "s", "Disputed accounts")}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 22})
fig, ax = plt.subplots(figsize=(10, 16), facecolor=BG); ax.set_facecolor(BG); y = 0
for row in ROWS:
    if row is None: y += .55; continue
    name, test = row; g = [r for r in R if test(r)]
    ax.axhline(y, color=LINE, lw=1, zorder=0)
    ax.text(0, y - .30, f"{name} ({len(g)})", color=INK, ha="left", va="bottom", transform=ax.get_yaxis_transform(), zorder=4, bbox=dict(facecolor=BG, edgecolor="none", pad=1.5))
    for k, (c, m, _) in KIND.items():
        ax.scatter([D.date.fromisoformat(r["date"]) for r in g if r["standing"] == k], [y] * sum(r["standing"] == k for r in g), s=120, marker=m, color=c, edgecolor=BG, linewidth=1.2, zorder=3, clip_on=False)
    y += 1
ax.set_ylim(y - .5, -.9); ax.set_xlim(D.date(2015, 1, 1), D.date(2020, 1, 20))
ax.xaxis.set_major_locator(M.YearLocator()); ax.xaxis.set_major_formatter(M.DateFormatter("%Y")); ax.xaxis.tick_top()
ax.grid(axis="x", color=LINE, lw=1); ax.set_axisbelow(True); ax.set_yticks([]); ax.tick_params(axis="x", colors=DIM, length=0, labelsize=21, pad=8)
for t in ax.get_xticklabels(): t.set_ha("left")
for s in ax.spines.values(): s.set_visible(False)
for day, t in ((D.date(2016, 2, 25), ""), (D.date(2017, 9, 15), "")): ax.axvline(day, color=DIM, lw=1.4, ls=(0, (4, 4)), zorder=1)
ax.legend(handles=[plt.Line2D([], [], ls="", marker=m, ms=11, color=c, label=t) for c, m, t in KIND.values()] + [plt.Line2D([], [], color=DIM, lw=1.4, ls=(0, (4, 4)), label="Closures: Feb 2016, Sep 2017")], loc="upper left", bbox_to_anchor=(-.01, 0), ncol=2, frameon=False, labelcolor=INK, fontsize=19, handletextpad=.5, columnspacing=1.2)
fig.savefig(os.path.join(H, "methods.png"), dpi=140, facecolor=BG, bbox_inches="tight", pad_inches=.18)
