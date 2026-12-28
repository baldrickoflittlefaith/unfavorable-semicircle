"""Compares each output printed on "Repeating the work" and on the pages it names with what the commands printed in the run of
25 December 2026 (runs/). Every line of a printed output must occur in the run of the same program.

    python3 -I analysis/repeat-page/v2/compare.py        in the project folder"""
import re
from pathlib import Path

runs = {p.stem: p.read_text() for p in Path("analysis/repeat-page/v2/runs").glob("*--*.txt")}
lines = {name: {line.strip() for line in text.splitlines()} for name, text in runs.items()}


def blocks(page):
    text = Path(f"wiki/pages/{page}.md").read_text()
    for found in re.findall(r"^```\n(.*?)^```", text, re.S | re.M):
        rows = [r.strip() for r in found.splitlines() if r.strip() and r.strip() != "..."]
        if len(rows) > 1 and not re.match(r"(python3|mkdir|cp|cd|ffmpeg|pip)\b", rows[-1]):
            yield [r for r in rows if not r.startswith("python3 ")]


for page in ("start/repeat", "second-channel/fend", "second-channel/fond", "second-channel/breadth", "second-channel/dual", "disputed/cullet",
             "disputed/node", "disputed/run", "disputed/third-channel", "start/programs", "twitter/twitter", "second-channel/harvest-sound"):
    print(page)
    for rows in blocks(page):
        name = max(lines, key=lambda n: sum(r in lines[n] for r in rows))
        missing = [r for r in rows if r not in lines[name]]
        if len(missing) == len(rows):
            print(f"   no run: {rows[0][:70]}")
        else:
            print(f"   {len(rows) - len(missing)} of {len(rows)} lines as in {name}", "" if not missing else "| other: " + " / ".join(m[:110] for m in missing[:4]))

print("saved outputs")
for saved, name in (("analysis/poem-page/read_poem.txt", "main--read-poem-py"), ("analysis/holdout-page/holdout.txt", "main--read-holdout-py")):
    rows = [r.strip() for r in Path(saved).read_text(errors="replace").splitlines() if r.strip()]
    missing = [r for r in rows if r not in lines[name]]
    print(f"   {saved}: {len(rows) - len(missing)} of {len(rows)} lines", missing[:3])
