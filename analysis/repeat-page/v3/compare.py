"""Compares each output printed on "Repeating the work" with what the commands printed in the runs of 25 December 2026
(runs/ and runs-changed/). Every line printed on the page must occur in the run of the same program.

    python3 -I analysis/repeat-page/v3/compare.py        in the project folder"""
import re
from pathlib import Path

here = Path("analysis/repeat-page/v3")
page = Path("wiki/pages/start/repeat.md").read_text()
for folder in ("runs", "runs-changed"):
    print(folder)
    runs = {p.stem: {line.strip() for line in p.read_text().splitlines()} for p in (here / folder).glob("*-py*.txt")}
    for found in re.findall(r"^```\n(.*?)^```", page, re.S | re.M):
        rows = [r.strip() for r in found.splitlines() if r.strip() and r.strip() != "..."]
        if re.match(r"(python3|env/bin/python|mkdir|cp|cd|ffmpeg)\b", rows[-1]):
            continue
        name = max(runs, key=lambda n: sum(r in runs[n] for r in rows))
        missing = [r for r in rows if r not in runs[name]]
        if len(missing) == len(rows):
            print(f"   not in this folder: {rows[0][:70]}")
        else:
            print(f"   {len(rows) - len(missing)} of {len(rows)} lines as in {name}", *missing[:3])
first, second = [{p.name: p.read_text() for p in (here / f).glob("*-py*.txt")} for f in ("runs", "runs-changed")]
both = [n for n in first if n in second and n != "fresh-py.txt"]            # in runs/, fresh.py stopped outside the project folder
print("outputs before and after the change of the programs:", sum(first[n] == second[n] for n in both), "of", len(both), "equal")
same = first["B-analysis-originals-page-fresh-py.txt"].split("\n", 1)[1] == second["fresh-py.txt"].split("\n", 1)[1]
print("fresh.py in the project folder before the change, and in the reader's folder after it:", "equal" if same else "DIFFERENT")
