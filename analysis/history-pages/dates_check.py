#!/usr/bin/env python3
"""Compare the date in the header of every wiki page with the dates at which the timeline links to it.   python3 -B analysis/history-pages/dates_check.py"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "wiki/pages"
year, at = "", {}
for line in (P / "start/timeline.md").read_text().split("\n"):
    if m := re.match(r"## (\d{4})$", line): year = m[1]
    if m := re.match(r"- \*\*(\d\d-\d\d)", line):
        for name in re.findall(r"\[\[([^]|#]+)", line): at.setdefault(name, []).append(year + "-" + m[1])
bad = missing = same = 0
for f in sorted(P.glob("*/*.md")):
    m = re.search(r"^date: *\"?(\d{4}-\d\d-\d\d)", f.read_text().split("\n---")[0], re.M)
    if not m: continue
    got = at.get(f.stem)
    if not got: missing += 1; print("not in timeline ", m[1], f.stem)
    elif m[1] not in got: bad += 1; print("differs         ", m[1], f.stem, "timeline:", " ".join(got))
    else: same += 1
print(same, "agree,", bad, "differ,", missing, "are not in the timeline")
