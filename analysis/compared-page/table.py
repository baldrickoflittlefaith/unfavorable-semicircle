#!/usr/bin/env python3
"""table.py: turns series.csv into the plain HTML table that wiki/build.py puts on the page "All series compared". wiki/assets/compared.js makes it sort and filter.
Run after make.py: python3 -B analysis/compared-page/table.py"""
import csv, html, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); e = lambda s: html.escape(str(s), quote=True)
sys.path.insert(0, os.path.join(H, "../../tools"))
import american   # series.csv keeps the words that count.py and other programs look for; the page shows them in American spelling
shown = lambda t: american.convert(t, lambda *_: None, own=True) if t else t
R = list(csv.DictReader(open(os.path.join(H, "series.csv"), encoding="utf-8")))
def clock(s):
    s = float(s)
    if s < 60: return f"{s:g} s"
    s = int(s); h, m, s = s // 3600, s // 60 % 60, s % 60
    return f"{h}:{m:02}:{s:02}" if h else f"{m}:{s:02}"
top = lambda t: re.split(" to |/", t)[-1]
def length(r): return " to ".join(dict.fromkeys(clock(x) for x in r["length_s"].split(" to "))) if r["length_s"] else ""
def size(r):
    if r["width"] and r["height"]: return f"{r['width']} × {r['height']}"
    return f"{r['width']} wide" if r["width"] else ""
def opens(r): return " ".join(f'<a href="{e(re.sub("^/#", "/viewer#", r[k]))}" aria-label="{e(shown(r["name"]) + ": " + t)}">{t}</a>' for k, t in (("player", "Video"), ("view3d", "3D"), ("composite", "Composite")) if r[k])
thousand = lambda t: re.sub(r"\d+", lambda m: f"{int(m[0]):,}" if len(m[0]) > 3 else m[0], t)
hertz = lambda r: "" if not r["sound_99_high"] else thousand(r["sound_99_high"] if r["sound_99_low"] == r["sound_99_high"] else f"{r['sound_99_low']} to {r['sound_99_high']}")
# key, heading, group of columns, kind (pick: a list of values, num: a number, text), what is shown, what it is sorted by
COLS = [("name", "Name", "", "text", None, None), ("open", "Open", "", "", opens, None),
        ("channel", "Channel", "", "pick", None, None), ("standing", "Account", "", "pick", None, None), ("date", "First posted", "", "text", None, None),
        ("videos", "Videos", "", "num", None, lambda r: r["videos_n"]), ("length", "Length", "", "num", length, lambda r: top(r["length_s"])),
        ("frame", "A frame is", "picture", "pick", None, None), ("source", "Source", "picture", "pick", None, None), ("source_sure", "Source is", "picture", "pick", None, None),
        ("size", "True size", "picture", "num", size, lambda r: r["width"]), ("size_sure", "Size is", "picture", "pick", None, None), ("order", "Order of sending", "picture", "pick", None, None), ("layer", "Second layer", "picture", "pick", None, None),
        ("frames", "Frames per video", "frames", "num", lambda r: thousand(r["frames"]), lambda r: top(r["frames"])), ("frame_size", "Pixels per frame", "frames", "pick", lambda r: r["frame_size"].replace(" x ", " × "), None),
        ("made_fps", "Made at, a second", "frames", "num", None, lambda r: r["made_fps"]), ("saved_fps", "Saved at, a second", "frames", "num", None, lambda r: top(r["saved_fps"])), ("repeats", "Repeats or losses", "frames", "text", None, None),
        ("dots", "Stray dots", "dots", "pick", None, None), ("dots_mean", "Dots per frame", "dots", "num", None, lambda r: r["dots_mean"]), ("dots_dark", "Share of dark dots", "dots", "num", None, lambda r: r["dots_dark"]),
        ("sound", "Sound", "sound", "pick", None, None), ("sound_sure", "Sound is", "sound", "text", None, None), ("rate", "Samples a second", "sound", "num", lambda r: thousand(r["sound_rate"]), lambda r: top(r["sound_rate"])), ("sound_channels", "Channels", "sound", "pick", None, None),
        ("hz", "99% below, Hz", "sound", "num", hertz, lambda r: r["sound_99_high"]),
        ("picture_shared", "Same picture in", "sharing", "text", None, None), ("sound_shared", "Same sound in", "sharing", "text", None, None), ("state", "State", "sharing", "pick", None, None)]
out = ['<div class="compared" id="compared"><table><thead><tr>' + "".join(f'<th scope="col" data-k="{k}" data-g="{g}" data-t="{t}">{h}</th>' for k, h, g, t, _, _ in COLS) + "</tr></thead><tbody>"]
for r in R:
    row = "<tr>"
    for k, _, g, t, show, by in COLS:
        text = show(r) if show else e(shown(r[k]))
        if k == "name": row += f'<th scope="row"><a href="/wiki/{r["page"]}">{text}</a></th>'; continue
        if k == "open": row += f"<td>{text}</td>"; continue
        v = by(r) if by else None
        row += f'<td data-v="{e(v)}">{text}</td>' if v else f"<td>{text}</td>"
    out.append(row + "</tr>")
out.append("</tbody></table></div>")
open(os.path.join(H, "table.html"), "w", encoding="utf-8").write("\n".join(out) + "\n"); print(len(R), "rows,", len(COLS), "columns")
