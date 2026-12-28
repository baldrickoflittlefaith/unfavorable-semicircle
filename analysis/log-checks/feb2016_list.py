#!/usr/bin/env python3
"""Compare the community's list of 23 February 2016 (all numbered videos except BRILL) with the first-channel videos we hold.
python3 -I analysis/log-checks/feb2016_list.py      Reads the .xlsx as plain XML; nothing in it is run."""
import csv, re, zipfile
from pathlib import Path
R = Path(__file__).resolve().parents[2]
z = zipfile.ZipFile(R / "sources/web-finds/google-sheets/1v8QMBkjsx_nonbrill_in_number_order.xlsx")
text = "".join(z.read(n).decode("utf-8", "replace") for n in z.namelist() if n.endswith(".xml") or n.endswith(".rels"))
theirs = set(re.findall(r"(?:watch\?v=|youtu\.be/)([\w-]{11})", text)) or set(re.findall(r">([\w-]{11})<", text))
ours = {r["youtube_id"] for r in csv.DictReader(open(R / "analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed"}
print("in their list", len(theirs), "| held", len(ours), "| in both", len(theirs & ours))
print("in their list but not held:", sorted(theirs - ours)[:20])
print("held but not in their list:", len(ours - theirs), sorted(ours - theirs)[:20])
