"""Compares each article's date and length with the UTC times of the timeline viewer and the lengths of the saved videos.
    nice python3 analysis/joining/dates.py > analysis/joining/dates.txt
Reads viewer/timeline/uploads.json (made by viewer/timeline.py). A span means that only a day, or no time, is known."""
import json, re, datetime as D
from pathlib import Path
R = Path(__file__).resolve().parents[2]; u = json.load(open(R / "viewer/timeline/uploads.json"))
t = lambda x: D.datetime.fromtimestamp(x, D.timezone.utc).strftime("%Y-%m-%d %H:%M")
by = {}
for s in u: by.setdefault(s["page"], []).append(s)
print("page\tfront matter\tseries\tfirst (UTC)\tlast (UTC)\tstretch in which the first lies, if its time is unknown\tnote")
for p in sorted((R / "wiki/pages").rglob("*.md")):
    m = re.search(r"^date: *(\S+)", p.read_text(), re.M); ss = by.get(p.stem, [])
    for s in ss:
        sp = next(((lo, hi) for a, b, lo, hi in s["spans"] if a == 0), None); d = m[1] if m else "-"
        f = t(s["first"])[:10]
        note = "" if s is not ss[0] else "same" if d == f and not sp else "inside" if sp and t(sp[0])[:10] <= d <= t(sp[1])[:10] else "DIFFERS"
        print(p.stem, d, s["name"], t(s["first"]), t(s["last"]), " to ".join(map(t, sp)) if sp else "", note, sep="\t")
